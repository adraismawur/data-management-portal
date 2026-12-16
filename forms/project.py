from wtforms import (
    Form,
    RadioField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import (
    InputRequired
)

from models import PROJECT_TYPE


class ProjectForm(Form):
    title = StringField(validators=[InputRequired()])
    description = StringField(validators=[InputRequired()])
    project_type = RadioField(
        label="Project type",
        choices=[t.value for t in PROJECT_TYPE],
    )
    funding_agency = SelectField(
        label="Funding Agency",
        choices=[
            "WUR",
            "NWO",
            "NWI-TTW",
            "EU",
            "None",
            "Other",
        ],
    )
    principal_researcher = StringField(validators=[InputRequired()])
    project_leaders = TextAreaField(
        label="Project leader(s)",
        description="A list of people responsible for the project with affiliation, one per line.",
        validators=[InputRequired()],
    )
    publications = TextAreaField(
        label="Publication(s)",
        description="References to publications using this data/code (if any). This also includes MSc thesis reports and otherwise unpublished chapters of PhD theses. Use DOI or URL.",
    )

    submit = SubmitField("Create new project")
