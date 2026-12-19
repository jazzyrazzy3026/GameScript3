use axum::{routing::get, Router};
use std::net::SocketAddr;
#[tokio::main]
async fn main() {
 tracing_subscriber::fmt::init();
 let app = gs3_server::app();
 let addr: SocketAddr = std::env::var("GS3_BIND").unwrap_or_else(|_| "127.0.0.1:8080".into()).parse().expect("valid GS3_BIND");
 let listener = tokio::net::TcpListener::bind(addr).await.expect("bind server");
 tracing::info!(%addr, "GameScript3 backend listening");
 axum::serve(listener, app).await.expect("serve API");
}