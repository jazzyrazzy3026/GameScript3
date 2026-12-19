pub mod api; pub mod config; pub mod errors; pub mod server; pub mod web; pub mod networking; pub mod database; pub mod storage;
pub fn app() -> axum::Router { api::router() }