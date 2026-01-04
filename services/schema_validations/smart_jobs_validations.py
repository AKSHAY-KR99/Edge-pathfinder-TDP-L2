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
    rank_info = fields.Dict(required=False, allow_none=True)
    query = fields.String(required=False, allow_none=True)
    type = fields.String(required=False, allow_none=True)


class ExpressInterestSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    job_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    rank_info = fields.Dict(required=False, allow_none=True)
    query = fields.String(required=False, allow_none=True)
    type = fields.String(required=False, allow_none=True)


class JobFeedbackSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    job_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    reason = fields.String(required=True, allow_none=True)
    rating = fields.Integer(required=True, strict=True, allow_none=False)
    relevant = fields.List(fields.String(validate=validate.Length(min=1)), required=True, allow_none=True)
    rank_info = fields.Dict(required=False, allow_none=True)
    preferred = fields.Boolean(required=False, allow_none=True)
    query = fields.String(required=False, allow_none=True)
    type = fields.String(required=False, allow_none=True)
    feedback_info = fields.Dict(required=False, allow_none=True)


class ApplyFiltersSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    pg_no = fields.Integer(required=False, strict=True, allow_none=False)
    smart_job_filters = fields.List(
        fields.Dict(keys=fields.String(validate=[validate.OneOf(["filter_id", "value"])], required=True),
                    values=fields.String(required=True)), required=True)
    standard_filters = fields.List(
        fields.Dict(keys=fields.String(validate=[validate.OneOf(["filter_id", "value"])], required=True),
                    values=fields.String(required=True)), required=True)
    smart_job_sorting = fields.String(required=False, allow_none=True)


class JobSearchSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    query = fields.String(required=True, allow_none=True)
    location = fields.String(required=True, allow_none=True)

class JobSearchApplyFilterSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    query = fields.String(required=True, allow_none=True)
    location = fields.String(required=True, allow_none=True)
    pg_no = fields.Integer(required=False, strict=True, allow_none=False)
    smart_job_filters = fields.List(
        fields.Dict(keys=fields.String(validate=[validate.OneOf(["filter_id", "value"])], required=True),
                    values=fields.String(required=True)), required=True)
    standard_filters = fields.List(
        fields.Dict(keys=fields.String(validate=[validate.OneOf(["filter_id", "value"])], required=True),
                    values=fields.String(required=True), required=False), required=True)
    smart_job_sorting = fields.String(required=False, allow_none=True)
    show_jobs = fields.List(fields.String(validate=validate.Length(min=1)),required=True, allow_none=True)



class JobCardInfoSchema(Schema):
    candidate_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    job_id = fields.String(required=True, validate=validate.Length(min=1), allow_none=False)
    rank_index = fields.Integer(required=False, allow_none=True)
    query = fields.String(required=False, allow_none=True)
    type = fields.String(required=False, allow_none=True)
    apply_flag = fields.Boolean(required=False, allow_none=True)
    bookmark_flag = fields.Boolean(required=False, allow_none=True)
    like_flag = fields.Boolean(required=False, allow_none=True)
    sorted_logic = fields.String(required=False, allow_none=True)
    filters = fields.List(fields.Dict(keys=fields.String(validate=[validate.OneOf(["filter_id", "value"])], required=True),
                          values=fields.String(required=True), required=False), required=False)
    click = fields.String(required=False, allow_none=True)
    dislike_flag = fields.Boolean(required=False, allow_none=True)
    location = fields.String(required=False, allow_none=True)
    job_meta_data = fields.Dict(required=False, allow_none=True)
    smart_job_rank_index = fields.Integer(required=False, allow_none=True)
    job_feedback = fields.Dict(required=False,allow_none=True)
    event_id = fields.String(required=False,allow_none=True)