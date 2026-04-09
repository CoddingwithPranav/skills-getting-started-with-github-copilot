def test_signup_then_unregister_updates_participants_state(client):
    email = "flow.student@mergington.edu"

    signup_response = client.post(
        "/activities/Science Club/signup",
        params={"email": email},
    )
    assert signup_response.status_code == 200

    activities_after_signup = client.get("/activities").json()
    assert email in activities_after_signup["Science Club"]["participants"]

    unregister_response = client.delete(
        "/activities/Science Club/participants",
        params={"email": email},
    )
    assert unregister_response.status_code == 200

    activities_after_unregister = client.get("/activities").json()
    assert email not in activities_after_unregister["Science Club"]["participants"]
