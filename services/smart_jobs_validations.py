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
    sorted_logic = fields.String(required=True)
    filters = fields.String(required=True, allow_none=True)


class BookmarkSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    job_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    rank_info = fields.Nested(RankInfoSchema, required=True)
    query = fields.String(required=True)
    type = fields.String(required=True)


class ExpressInterestSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    job_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    rank_info = fields.Nested(RankInfoSchema, required=True)
    query = fields.String(required=True)
    type = fields.String(required=True)


class JobFeedbackSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    job_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    reason = fields.String(required=True)
    rating = fields.Integer(required=True, strict=True)
    relevant = fields.List(fields.String(validate=validate.Length(min=1)), required=True)
    rank_info = fields.Nested(RankInfoSchema, required=True)
    preferred = fields.Boolean(required=True)
    query = fields.String(required=True)
    type = fields.String(required=True)
    feedback_info = fields.String(required=True)


class ApplyFiltersSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    pg_no = fields.Integer(required=True, strict=True)
    smart_job_filters = fields.List(
        fields.Dict(keys=fields.String(validate=[validate.OneOf(["filter_id", "value"])], required=True),
                    values=fields.String(required=True)), required=True)
    standard_filters = fields.List(
        fields.Dict(keys=fields.String(validate=[validate.OneOf(["filter_id", "value"])], required=True),
                    values=fields.String(required=True)), required=True)
    smart_job_sorting = fields.String(required=True)


class JobSearchSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    query = fields.String(required=True)
    location = fields.String(required=True)


class JobCardInfoSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    job_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    rank_info = fields.Nested(RankInfoSchema, required=True)
    query = fields.String(required=True)
    type = fields.String(required=True)

