from gs3.client.connection import APIClient
def test_default_local_endpoint():assert APIClient().base_url.startswith('http')