from flask import flash, json, redirect, render_template, request, url_for

from flask_login import current_user
from forms.archive import ArchiveRequestForm
from forms.dmp import DataManagementPlanForm
from sqlalchemy import Select, insert, select

from models import PROJECT_TYPE, Document, User, db

from forms.project import ProjectForm
from models import Project
from project import bp_project


@bp_project.route("/new", methods=["GET", "POST"])
def new():
    form = ProjectForm(request.form)

    if request.method == "POST":
        form.project_type.data = [
            t for t in PROJECT_TYPE if t.value == form.project_type.data
        ][0]

        project = Project.from_form(form)

        project.users.append(current_user)

        db.session.add(project)

        db.session.commit()

        return redirect(url_for("project.view", project_id=project.id))

    return render_template("project/new.j2", form=form)


@bp_project.route("/view/<project_id>")
def view(project_id: int):
    statement = select(Project).where(Project.id == project_id)

    project = db.session.scalar(statement)

    if not project:
        return redirect(url_for("project.list"))

    return render_template("project/view.j2", project=project)


@bp_project.route("/list")
def list():
    statement = Select(Project).where(Project.users.any(User.id == current_user.id))

    projects = db.session.scalars(statement).all()

    return render_template("project/list.j2", projects=projects)


form_types = {
    "DMP": DataManagementPlanForm,
    "ARF": ArchiveRequestForm,
}


@bp_project.route("/<project_id>/form/new/<form_type>", methods=["GET", "POST"])
def form_new(project_id: int, form_type: str):
    if form_type not in form_types:
        flash(f"Unknown form type: {form_type}", "error")
        return redirect(url_for("project.view", project_id=project_id))

    form = form_types[form_type](request.form)

    if request.method == "POST":
        content = json.dumps(form.data)

        document = Document(form_type, content, project_id)

        db.session.add(document)

        db.session.commit()

        return redirect(url_for("project.view", project_id=project_id))

    return render_template("project/form_new.j2", form=form)


@bp_project.route("/<project_id>/form/view/<form_id>")
def form_view(project_id: int, form_id: int):
    statement = select(Document).where(Document.id == form_id)

    document = db.session.scalar(statement)

    data = json.loads(document.content)

    form = form_types[document.form_type](request.form, data=data)

    return render_template("project/form_view.j2", form=form)
