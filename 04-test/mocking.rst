
Exercise 6: Mocking
-------------------

Use mocking to replace dependencies during testing.
This is useful when your endpoint calls external services or databases.

Install pytest-mock:

.. code-block:: bash

    uv add --dev pytest-mock

Mock the prediction function to test the endpoint independently:

.. code-block:: python

    from unittest.mock import patch

    def test_endpoint_with_mocked_prediction(client, valid_penguin, valid_prediction):
        with patch("app.predict_species", return_value=valid_prediction):
            response = client.post("/penguins/predict", json=valid_penguin)
            assert response.status_code == 200
            assert response.json()["species"] == "Gentoo"

Add a **fixture** ``valid_prediction`` so that the test passes.

You can also use the ``mocker`` fixture from pytest-mock:

.. code-block:: python

    def test_with_mocker(client, valid_penguin, mocker):
        mocker.patch("app.predict_species", return_value="Gentoo")
        response = client.post("/penguins/predict", json=valid_penguin)
        ...
