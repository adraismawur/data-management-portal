from flask import flash, json, redirect, render_template, request, url_for
from sqlalchemy import select

from archive import bp_archive

from forms.archive import ArchiveRequestForm

from forms.archive_location import LOCATION_TYPE_FORMS
from models import (
    ArchiveLocation,
    ArchiveLocationState,
    ArchiveLocationType,
    db,
    Archive,
)


@bp_archive.route("/new/<project_id>", methods=["GET", "POST"])
def new(project_id: int):
    form = ArchiveRequestForm(request.form)

    if request.method == "POST":
        new_archive = Archive(project_id)

        db.session.add(new_archive)

        for location_type in form.storage_locations.data:
            location_type: ArchiveLocationType

            new_archive.locations.append(
                ArchiveLocation(new_archive.id, location_type=location_type)
            )

        db.session.commit()

        return redirect(url_for("archive.view", archive_id=new_archive.id))

    return render_template("archive/new.j2", form=form)


@bp_archive.route("/view/<archive_id>")
def view(archive_id: int):
    statement = select(Archive).where(Archive.id == archive_id)

    archive = db.session.scalar(statement)

    return render_template("archive/view.j2", archive=archive)


@bp_archive.route("/edit/location/<location_id>", methods=["GET", "POST"])
def edit_location(location_id: int):
    statement = select(ArchiveLocation).where(ArchiveLocation.id == location_id)

    location = db.session.scalar(statement)

    form = LOCATION_TYPE_FORMS[location.type_](request.form)

    if request.method == "POST":
        location.state = ArchiveLocationState.SUBMITTED

        db.session.commit()

    return render_template(
        "archive/edit_location.j2",
        location=location,
        form=form,
    )
