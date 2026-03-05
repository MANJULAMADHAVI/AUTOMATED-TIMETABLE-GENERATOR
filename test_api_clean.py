"""
Comprehensive API Testing and Error Logging Script - No Emojis Version
Tests all endpoints and logs errors with details
"""
import requests
import json
from datetime import datetime
import time

# Configuration
API_BASE_URL = 'http://localhost:8000/api'
LOG_FILE = 'api_detailed_error_log.json'

# Test results storage
test_results = {
    'timestamp': datetime.now().isoformat(),
    'results': [],
    'summary': {
        'total': 0,
        'passed': 0,
        'failed': 0
    }
}

def log_test(endpoint, method, status, response_data, error=None):
    """Log test results"""
    result = {
        'endpoint': endpoint,
        'method': method,
        'status': status,
        'passed': status in [200, 201, 204],
        'timestamp': datetime.now().isoformat(),
        'response': str(response_data)[:200] if response_data else None,
        'error': str(error) if error else None
    }
    
    test_results['results'].append(result)
    test_results['summary']['total'] += 1
    
    if result['passed']:
        test_results['summary']['passed'] += 1
        print("[OK] {0:6} {1:40} -> {2}".format(method, endpoint, status))
    else:
        test_results['summary']['failed'] += 1
        print("[FAIL] {0:6} {1:40} -> {2} | {3}".format(method, endpoint, status, error))

def test_endpoint(endpoint, method='GET', data=None):
    """Test a single endpoint"""
    url = "{0}{1}".format(API_BASE_URL, endpoint)
    try:
        print("\n[TEST] {0} {1}".format(method, endpoint))
        
        if method == 'GET':
            response = requests.get(url, timeout=5)
        elif method == 'POST':
            response = requests.post(url, json=data, timeout=5)
        elif method == 'PUT':
            response = requests.put(url, json=data, timeout=5)
        else:
            response = requests.request(method, url, json=data, timeout=5)
        
        try:
            response_data = response.json()
        except:
            response_data = response.text
        
        log_test(endpoint, method, response.status_code, response_data)
        return response.status_code, response_data
        
    except requests.exceptions.ConnectionError as e:
        log_test(endpoint, method, 'CONN_ERROR', None, "Connection refused: {0}".format(str(e)))
        return None, None
    except requests.exceptions.Timeout:
        log_test(endpoint, method, 'TIMEOUT', None, "Request timed out")
        return None, None
    except Exception as e:
        log_test(endpoint, method, 'ERROR', None, str(e))
        return None, None

def run_all_tests():
    """Run all API tests"""
    print("=" * 80)
    print("[START] COMPREHENSIVE API TEST SUITE")
    print("=" * 80)
    print("Base URL: {0}".format(API_BASE_URL))
    print("Start Time: {0}\n".format(datetime.now()))
    
    # Test basic endpoints
    print("\n[SECTION] BASIC ENDPOINT TESTS")
    print("-" * 80)
    test_endpoint("/")
    test_endpoint("/departments/")
    test_endpoint("/subjects/")
    test_endpoint("/faculty/")
    test_endpoint("/rooms/")
    test_endpoint("/classes/")
    
    # Test data loading endpoints
    print("\n[SECTION] DATA ENDPOINTS")
    print("-" * 80)
    
    # Get sample data
    status, depts = test_endpoint("/departments/")
    if depts and isinstance(depts, list) and len(depts) > 0:
        dept_id = depts[0].get('id') if isinstance(depts, list) else None
        if dept_id:
            test_endpoint("/departments/{0}/".format(dept_id))
    
    status, subjects = test_endpoint("/subjects/")
    status, faculty = test_endpoint("/faculty/")
    status, rooms = test_endpoint("/rooms/")
    status, classes_data = test_endpoint("/classes/")
    
    # Test timetable endpoints
    print("\n[SECTION] TIMETABLE ENDPOINTS")
    print("-" * 80)
    test_endpoint("/timetables/")
    
    # Test with sample data
    sample_payload = {
        "subject_ids": [1, 2],
        "faculty_ids": [1, 2],
        "periods": 5,
        "duration": 50
    }
    
    status, gen_response = test_endpoint("/timetables/generate/", 'POST', sample_payload)
    
    # Test filtering and search
    print("\n[SECTION] FILTER & SEARCH ENDPOINTS")
    print("-" * 80)
    test_endpoint("/departments/?search=CSE")
    test_endpoint("/subjects/?search=Data")
    test_endpoint("/faculty/?search=dr")
    test_endpoint("/timetables/?status=draft")
    
    # Test logs
    print("\n[SECTION] LOG ENDPOINTS")
    print("-" * 80)
    test_endpoint("/logs/")
    
    # Print summary
    print("\n" + "=" * 80)
    print("[SUMMARY] TEST RESULTS")
    print("=" * 80)
    print("Total Tests: {0}".format(test_results['summary']['total']))
    print("Passed: {0}".format(test_results['summary']['passed']))
    print("Failed: {0}".format(test_results['summary']['failed']))
    print("Success Rate: {0:.1f}%".format((test_results['summary']['passed'] / max(1, test_results['summary']['total']) * 100)))
    print("End Time: {0}".format(datetime.now()))
    print("=" * 80)
    
    # Save detailed log
    with open(LOG_FILE, 'w') as f:
        f.write(json.dumps(test_results, indent=2))
    
    print("\nDetailed logs saved to: {0}".format(LOG_FILE))
    
    return test_results

if __name__ == '__main__':
    results = run_all_tests()
    
    # Print any critical failures
    if results['summary']['failed'] > 0:
        print("\n[ERRORS] FAILED TESTS DETAILS:")
        print("-" * 80)
        for result in results['results']:
            if not result['passed']:
                print("\n[FAIL] {0} {1}".format(result['method'], result['endpoint']))
                print("Status: {0}".format(result['status']))
                print("Error: {0}".format(result['error']))
                if result['response']:
                    print("Response: {0}".format(result['response']))
