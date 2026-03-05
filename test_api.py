"""
Comprehensive API Testing and Error Logging Script
Tests all endpoints and logs errors with details
"""
import requests
import json
from datetime import datetime
import time

# Configuration
API_BASE_URL = 'http://localhost:8000/api'
LOG_FILE = 'api_test_log.txt'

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
        print(f"[OK]   {method:6} {endpoint:40}-> {status}")
    else:
        test_results['summary']['failed'] += 1
        print(f"[FAIL] {method:6} {endpoint:40} -> {status} | {error}")

def test_endpoint(endpoint, method='GET', data=None):
    """Test a single endpoint"""
    url = f"{API_BASE_URL}{endpoint}"
    try:
        print(f"\n[TEST] Testing: {method} {endpoint}")
        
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
        log_test(endpoint, method, 'CONN_ERROR', None, f"Connection refused: {e}")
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
    print("[*] COMPREHENSIVE API TEST SUITE")
    print("=" * 80)
    print("Base URL: " + API_BASE_URL)
    print("Start Time: " + str(datetime.now()) + "\n")
    
    # Test basic endpoints
    print("\n[TEST] BASIC ENDPOINT TESTS")
    print("-" * 80)
    test_endpoint("/")
    test_endpoint("/departments/")
    test_endpoint("/subjects/")
    test_endpoint("/faculty/")
    test_endpoint("/rooms/")
    test_endpoint("/classes/")
    
    # Test data loading endpoints
    print("\n[DATA] DATA ENDPOINTS")
    print("-" * 80)
    
    # Get sample data
    status, depts = test_endpoint("/departments/")
    if depts and isinstance(depts, list) and len(depts) > 0:
        dept_id = depts[0].get('id') if isinstance(depts, list) else None
        if dept_id:
            test_endpoint(f"/departments/{dept_id}/")
    
    status, subjects = test_endpoint("/subjects/")
    status, faculty = test_endpoint("/faculty/")
    status, rooms = test_endpoint("/rooms/")
    status, classes = test_endpoint("/classes/")
    
    # Test timetable endpoints
    print("\n[CALENDAR] TIMETABLE ENDPOINTS")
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
    print("\n[SEARCH] FILTER & SEARCH ENDPOINTS")
    print("-" * 80)
    test_endpoint("/departments/?search=CSE")
    test_endpoint("/subjects/?search=Data")
    test_endpoint("/faculty/?search=dr")
    test_endpoint("/timetables/?status=draft")
    
    # Test logs
    print("\n[LOGS] LOG ENDPOINTS")
    print("-" * 80)
    test_endpoint("/logs/")
    
    # Print summary
    print("\n" + "=" * 80)
    print("[SUMMARY] TEST SUMMARY")
    print("=" * 80)
    print(f"Total Tests: {test_results['summary']['total']}")
    print(f"Passed: {test_results['summary']['passed']} [OK]")
    print(f"Failed: {test_results['summary']['failed']} [FAIL]")
    print(f"Success Rate: {(test_results['summary']['passed'] / max(1, test_results['summary']['total']) * 100):.1f}%")
    print(f"End Time: {datetime.now()}")
    print("=" * 80)
    
    # Save detailed log
    with open(LOG_FILE, 'w') as f:
        f.write(json.dumps(test_results, indent=2))
    
    print(f"\n[SAVED] Detailed logs saved to: {LOG_FILE}")
    
    return test_results

if __name__ == '__main__':
    results = run_all_tests()
    
    # Print any critical failures
    if results['summary']['failed'] > 0:
        print("\n[WARNING] FAILED TESTS DETAILS:")
        print("-" * 80)
        for result in results['results']:
            if not result['passed']:
                print(f"\n[FAIL] {result['method']} {result['endpoint']}")
                print(f"   Status: {result['status']}")
                print(f"   Error: {result['error']}")
                if result['response']:
                    print(f"   Response: {result['response']}")

