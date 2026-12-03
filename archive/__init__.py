from flask import Blueprint

bp_archive = Blueprint("archive", __file__, url_prefix="/archive")

from archive import views
