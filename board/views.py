from flask import render_template
from flask_login import current_user

from models import PROJECT_TYPE, ArchiveLocationState, User, db
from sqlalchemy import Select, select

from board import bp_board
from models import Project


@bp_board.route("/")
def overview():
    statement = Select(Project).where(Project.users.any(User.id == current_user.id))

    projects = db.session.scalars(statement).all()

    return render_template(
        "board/overview.j2", projects=projects, state_enum=ArchiveLocationState
    )
