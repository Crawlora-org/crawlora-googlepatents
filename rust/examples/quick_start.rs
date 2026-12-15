use crawlora_googlepatents::{
    Client, GooglepatentsSearchParams, ModelGooglepatentsSearchResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .googlepatents
        .search(GooglepatentsSearchParams {
            q: Some("wireless charging".to_owned()),
            num: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelGooglepatentsSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
