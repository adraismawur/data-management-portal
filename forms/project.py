from wtforms import (
    Form,
    RadioField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)


class ProjectForm(Form):
    title = StringField()
    description = StringField()
    project_type = RadioField(
        label="Project type",
        choices=[
            "PhD thesis chapter",
            "MSc thesis",
            "Journal Article",
            "Other",
        ],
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
    principal_researcher = StringField()
    project_leaders = TextAreaField(
        label="Project leader(s)",
        description="A list of people responsible for the project with affiliation, one per line.",
    )
    publications = TextAreaField(
        label="Publication(s)",
        description="References to publications using this data/code (if any). This also includes MSc thesis reports and otherwise unpublished chapters of PhD theses. Use DOI or URL.",
    )

    submit = SubmitField("Create new project")
