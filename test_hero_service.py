import pytest
from unittest.mock import patch
from hero_service import get_tallest_hero
from requests.exceptions import RequestException


@pytest.fixture
def mock_hero():
    def _create(gender, occupation, height):
        height_list = ["-", f"{height} cm"] if isinstance(height, int) else ["-", "-"]
        return {
            "appearance": {"gender": gender, "height": height_list},
            "work": {"occupation": occupation}
        }
    return _create


@patch('hero_service.requests.get')
def test_find_tallest_male_with_job(mock_get, mock_hero):
    mock_get.return_value.json.return_value = [
        mock_hero("Male", "Engineer", 180),
        mock_hero("Male", "Doctor", 190),
        mock_hero("Female", "Engineer", 170),
        mock_hero("Male", "-", 200)
    ]
    
    result = get_tallest_hero("Male", True)
    
    assert result is not None
    assert result["appearance"]["height"][1] == "190 cm"
    assert result["work"]["occupation"] == "Doctor"
    
    
@patch('hero_service.requests.get')
def test_find_tallest_female_without_job(mock_get, mock_hero):
    mock_get.return_value.json.return_value = [
        mock_hero("Female", "-", 160),
        mock_hero("Female", "-", 170),
        mock_hero("Male", "Engineer", 180)
    ]
    
    result = get_tallest_hero("Female", False)
    
    assert result is not None
    assert result["appearance"]["height"][1] == "170 cm"
    assert result["work"]["occupation"] == "-"
    
@patch('hero_service.requests.get')
def test_skips_invalid_height(mock_get, mock_hero):
    mock_get.return_value.json.return_value = [
        mock_hero("Male", "Engineer", None),
        mock_hero("Male", "Doctor", 190)
    ]
    
    result = get_tallest_hero("Male", True)
    
    assert result is not None
    assert result["appearance"]["height"][1] == "190 cm"
    
    
@patch('hero_service.requests.get')
def test_returns_none_for_unknown_gender(mock_get, mock_hero):
    mock_get.return_value.json.return_value = [
        mock_hero("Male", "Engineer", 180),
    ]
    result = get_tallest_hero("Animal", True)
    assert result is None
    
    
@patch('hero_service.requests.get')
def test_return_none_for_network_error(mock_get):
    mock_get.side_effect = RequestException("Network error")
    
    result = get_tallest_hero("Male", True)
    assert result is None