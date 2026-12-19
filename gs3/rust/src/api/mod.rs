use axum::{routing::{get,post}, Json, Router}; use serde_json::{json,Value};
pub fn router()->Router { Router::new().route("/health",get(health)).route("/v1/server",get(server_info)).route("/v1/projects/publish",post(publish)) }
async fn health()->Json<Value>{Json(json!({"status":"ok","service":"gs3-server"}))}
async fn server_info()->Json<Value>{Json(json!({"configured":false,"message":"Authentication and persistent server registration require deployment configuration."}))}
async fn publish(Json(payload):Json<Value>)->Json<Value>{Json(json!({"accepted":false,"message":"Project upload storage is not configured. Configure GS3_STORAGE and an authenticated storage adapter.","received_file_entries":payload.get("files").and_then(Value::as_array).map_or(0,|x|x.len())}))}