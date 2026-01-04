from datetime import datetime

from marshmallow import Schema, fields, ValidationError, validates_schema, post_load, validate, pre_load


def strip_date(data: dict, key: str, fmt="%Y-%m-%d") -> datetime:
    try:
        if data[key] is None:
            return None
        return datetime.strptime(data[key], fmt)
    except ValueError as err:
        raise ValidationError({key: str(err)})


class VisaDetailsWriteSchema(Schema):
    id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    visa_type = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    country = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    valid_from = fields.String(required=True, allow_none=True)
    valid_till = fields.String(required=True, allow_none=True)

    @validates_schema
    def validate_dates(self, data, **kwargs):
        min_date = strip_date(data, 'valid_from')
        max_date = strip_date(data, 'valid_till')
        if min_date is not None and max_date is not None:
            if min_date > max_date:
                raise ValidationError("Valid from date should be lesser than Valid to date")


class EmployeeSkillListSchema(Schema):
    id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    name = fields.String(required=True, allow_none=False, validate=validate.Length(min=1))
    skill_type = fields.String(required=True, allow_none=False,
                               validate=[validate.OneOf(['primary', 'secondary'])])
    proficiency = fields.String(required=True, allow_none=True)
    experience_in_years = fields.Integer(required=True, allow_none=True)
    experience_in_months = fields.Integer(required=True, allow_none=True)
    last_used_month = fields.Integer(required=True, allow_none=True)
    last_used_year = fields.Integer(required=True, allow_none=True)


class ApplicableDomainSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    domains = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)


class ApplicableTitlesSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    titles = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)


class CertificateSchema(Schema):
    id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    title = fields.String(required=True, validate=validate.Length(min=1), allow_none=True)
    certificate_id = fields.String(required=True, allow_none=True)
    skills = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    certificate_url = fields.String(required=True, allow_none=True)
    image_url = fields.String(required=True, allow_none=True)
    valid_from = fields.String(required=True, allow_none=False)
    valid_to = fields.String(required=True, allow_none=True)
    issued_by = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    expires = fields.Boolean(required=True, allow_none=True)
    extension_type = fields.String(allow_none=True)
    file_name = fields.String(allow_none=True)

    @validates_schema
    def validate_dates(self, data, **kwargs):
        min_date = strip_date(data, 'valid_from')
        max_date = strip_date(data, 'valid_to')
        if min_date is not None and max_date is not None:
            if min_date > max_date:
                raise ValidationError("Valid from date should be lesser than Valid to date")


class EducationSchema(Schema):
    id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    institute = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    course = fields.String(required=True, validate=validate.Length(min=1), allow_none=True)
    start_date = fields.String(required=True, allow_none=False, validate=validate.Length(min=1))
    end_date = fields.String(required=True, allow_none=True)
    location_id = fields.String(required=False, allow_none=True)
    score = fields.String(required=True, allow_none=True)
    studying = fields.Boolean(required=True, allow_none=True)

    @validates_schema
    def validate_dates(self, data, **kwargs):
        min_date = strip_date(data, 'start_date')
        max_date = strip_date(data, 'end_date')
        if min_date is not None and max_date is not None:
            if min_date > max_date:
                raise ValidationError("start_date should be lesser than end_date")


class WorkExperienceSchema(Schema):
    id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    title = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    employment_type = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    company = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    start_date = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    end_date = fields.String(required=True, allow_none=True)
    location_id = fields.String(required=True, allow_none=True)
    current_working_status = fields.Boolean(required=True, allow_none=False)
    responsibilities = fields.String(required=True, allow_none=True)

    @validates_schema
    def validate_dates(self, data, **kwargs):
        min_date = strip_date(data, 'start_date')
        max_date = strip_date(data, 'end_date')
        if min_date is not None and max_date is not None:
            if min_date > max_date:
                raise ValidationError("start_date should be lesser than end_date")


class PreferencesSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    accounts = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    functions = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    grades = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    locations = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    managers = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    skills = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    roles = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    titles = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    event_payload = fields.Dict(required=False, allow_none=True)

class SocialProfileSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    linkedin = fields.String(required=True, allow_none=True)
    twitter = fields.String(required=True, allow_none=True)
    stackoverflow = fields.String(required=True, allow_none=True)
    github = fields.String(required=True, allow_none=True)


class EmployeeResumeSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    file_name = fields.String(required=True, allow_none=False)
    resume_text = fields.String(required=True, allow_none=False)


class EmployeeCertificateSchema(Schema):
    certificate = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    extension_type = fields.String(required=True, allow_none=False)
    file_name = fields.String(required=True, allow_none=False)
    id = fields.String(required=True, allow_none=True)


class ProjectEmployeeSchema(Schema):
    id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    project_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    assignment_start_date = fields.String(required=True, allow_none=False, validate=validate.Length(min=1))
    assignment_end_date = fields.String(required=True, allow_none=True, validate=validate.Length(min=1))
    responsibilities = fields.String(required=True, allow_none=True)
    is_current_employee = fields.Boolean(required=True, allow_none=True)
    role_id = fields.String(required=True, allow_none=True)
    skills = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    account_id = fields.String(required=True, allow_none=True)
    project_name = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    allocation_percentage = fields.Integer(required=True, allow_none=True)
    members = fields.List(fields.String(allow_none=True), required=True, allow_none=True)

    @validates_schema
    def validate_dates(self, data, **kwargs):
        min_date = strip_date(data, 'assignment_start_date')
        max_date = strip_date(data, 'assignment_end_date')
        if min_date is not None and max_date is not None:
            if min_date > max_date:
                raise ValidationError("start_date should be lesser than end_date")
