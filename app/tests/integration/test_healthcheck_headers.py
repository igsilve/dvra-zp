def test_healthcheck_response_headers(anon_client):
    """
    Checks the response headers returned by the "/healthcheck" endpoint.

    Confirms that the endpoint responds with HTTP 200 and does NOT disclose the
    framework/version via an "X-Powered-By" header (information-exposure fix).
    """

    response = anon_client.get("/healthcheck")
    assert response.status_code == 200
    assert response.headers.get("X-Powered-By") is None
