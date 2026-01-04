from datetime import datetime

from marshmallow import Schema, fields, ValidationError, validates_schema, post_load, validate, pre_load


def strip_date(data: dict, key: str, fmt="%Y-%m-%d") -> datetime:
    try:
        if data[key] is None:
            return None
        return datetime.strptime(data[key], fmt)
    except ValueError as err:
        raise ValidationError({key: str(err)})


class RankInfoSchema(Schema):
    rank_index = fields.Integer(required=True, strict=True)
    sorted_logic = fields.String(required=True, allow_none=True)
    filters = fields.String(required=True, allow_none=True)


class SpecializationFeedbackSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    specialization_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    liked = fields.Boolean(required=True, allow_none=True)
    rank = fields.Integer(required=True, strict=True, allow_none=True)
    feedback = fields.String(required=True, allow_none=True)
    skills = fields.Dict(required=True, allow_none=True)
    candidates_percent = fields.String(required=True, allow_none=True)
    rank_info = fields.Dict(required=False, allow_none=True)
    Specialisation_mandatory_flag = fields.Boolean(required=False, allow_none=True)


class CreateSpecializationSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    id = fields.String(required=True, allow_none=True)
    specialization_name = fields.String(required=True, allow_none=True)
    specialization_reason = fields.String(required=True, allow_none=True)
    specialization_interest = fields.Boolean(required=True, allow_none=True)
    active = fields.Boolean(required=True, allow_none=True)
    specialization_skills = fields.List(fields.Dict(), required=True, allow_none=False)
    rank_info = fields.Dict(required=False, allow_none=True)


class SpecializationSkillsDictSchema(Schema):
    skill_name = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    trending = fields.Boolean(required=True, allow_none=True)
    skill_match = fields.Boolean(required=True, allow_none=True)
    skill_type = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    skill_proficiency = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)


class AddInterestedSpecializationSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    id = fields.String(required=True, allow_none=True)
    specialization_name = fields.String(required=True, allow_none=True)
    specialization_reason = fields.String(required=True, allow_none=True)
    specialization_interest = fields.Boolean(required=True, allow_none=True)
    active = fields.Boolean(required=True, allow_none=True)
    specialization_skills = fields.List(fields.Dict(), required=True, allow_none=False)
    rank_info = fields.Dict(required=False, allow_none=True)
    feedback_info = fields.Dict(required=False, allow_none=True)
    Specialisation_mandatory_flag = fields.Boolean(required=False, allow_none=True)


class SkillFeedbackSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    skill_name = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    liked = fields.Boolean(required=True, allow_none=True)
    rank = fields.Integer(required=True, strict=True, allow_none=True)
    feedback = fields.String(required=True, allow_none=True)
    rank_info = fields.Dict(required=False, allow_none=True)


class AddInterestInSkillSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    skill_name = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)


class RevokeInterestSpecializationSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    specialization_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    rank_info = fields.Dict(required=False, allow_none=True)


class RevokeInterestInSkillSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    rank_info = fields.Dict(required=False, allow_none=True)
