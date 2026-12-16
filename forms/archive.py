from wtforms import (
    Form,
    SelectMultipleField,
    SubmitField,
)

from models import ArchiveLocationType


class ArchiveRequestForm(Form):

    submit = SubmitField("Next")
    storage_locations = SelectMultipleField(
        label="Data storage location(s)",
        description="Select all applicable options",
        choices=list(ArchiveLocationType),
    )


class ArchiveDataTypeForm(Form):
    data_types = SelectMultipleField(
        description="Select all types and/or formats of data associated with the project.",
        choices=[
            "Raw sequence data",
            "Processed sequence data",
            "Raw metabolomics data",
            "Processed metabolomics data",
            "Database",
            "Code/Scripts",
            "Documentation",
            "Lab Journal",
            "Model",
            "Annotated sequence data",
            "Annotated matabolomics data",
            "Other",
        ],
        submit=SubmitField("Next"),
    )
