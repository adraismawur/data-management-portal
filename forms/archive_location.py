from wtforms import Form, StringField, SubmitField, TextAreaField

from models import ArchiveLocationType


class WurStorageForm(Form):
    path = StringField()

    submit = SubmitField("Save")


class ExternalHardDriveForm(Form):
    submit = SubmitField("Save")


class GitForm(Form):
    repo_location = StringField("Repository location URL")

    submit = SubmitField("Save")


class DataDryadForm(Form):
    submit = SubmitField("Save")


class NCBIForm(Form):
    submit = SubmitField("Save")


class ENAForm(Form):
    submit = SubmitField("Save")


class DANSForm(Form):
    submit = SubmitField("Save")


class EvernoteForm(Form):
    submit = SubmitField("Save")


class ZenodoForm(Form):
    submit = SubmitField("Save")


class OtherForm(Form):
    submit = SubmitField("Save")


LOCATION_TYPE_FORMS = {
    ArchiveLocationType.SERVER_STORAGE: WurStorageForm,
    ArchiveLocationType.EXTERNAL_HDD: ExternalHardDriveForm,
    ArchiveLocationType.GITLAB: GitForm,
    ArchiveLocationType.GITHUB: GitForm,
    ArchiveLocationType.DATA_DRYAD: DataDryadForm,
    ArchiveLocationType.NCBI: NCBIForm,
    ArchiveLocationType.ENA: ENAForm,
    ArchiveLocationType.DANS: DANSForm,
    ArchiveLocationType.EVERNOTE: EvernoteForm,
    ArchiveLocationType.ZENODO: ZenodoForm,
    ArchiveLocationType.OTHER: OtherForm,
}
