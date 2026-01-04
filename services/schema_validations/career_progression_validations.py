from datetime import datetime

from marshmallow import Schema, fields, ValidationError, validate


def strip_date(data: dict, key: str, fmt="%Y-%m-%d") -> datetime:
    try:
        if data[key] is None:
            return None
        return datetime.strptime(data[key], fmt)
    except ValueError as err:
        raise ValidationError({key: str(err)})


class RoleToSkillRecommendationsSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    role_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    title = fields.String(required=True, validate=validate.Length(min=1), allow_none=True)
    skills = fields.List(fields.String(required=True, validate=validate.Length(min=1)), allow_none=True)


class ExpressInterestRoleSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    role_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)


class BookmarkCareerPathSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    role_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    role_name = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)


class CreateCareerPathSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    current_role = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    aspired_role = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)


class RevokeCareerPathInterestSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    role_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    active = fields.Boolean(required=True, allow_none=True)


class MarkCompletedCoursesSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    course_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)


class AddInterestedCoursesSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    course_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)


class CourseSkillsSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    course_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    skill = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)