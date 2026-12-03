from flask import flash, json, redirect, render_template, request, url_for
from sqlalchemy import select

from archive import bp_archive

from forms.archive import ArchivalRequestForm

from models import db, Archival


@bp_archive.route("/new/<project_id>", methods=["GET", "POST"])
def new(project_id: int):
    form = ArchivalRequestForm(request.form)

    if request.method == "POST":
        new_archival = Archival(project_id)

        flash(form.storage_locations.data)

        db.session.add(new_archival)

        db.session.commit()

        return redirect(url_for("archive.edit", archive_id=new_archival.id))

    return render_template("archive/new.j2", form=form)


@bp_archive.route("/edit/<archive_id>")
def edit(archive_id: int):
    statement = select(Archival).where(Archival.id == archive_id)

    archive = db.session.scalar(statement)

    return render_template("archive/edit.j2", archive=archive)
