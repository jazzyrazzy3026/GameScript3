use axum::{http::StatusCode, response::{IntoResponse, Response}};
pub struct ApiError(pub StatusCode, pub String);
impl IntoResponse for ApiError { fn into_response(self)->Response {(self.0,self.1).into_response()} }