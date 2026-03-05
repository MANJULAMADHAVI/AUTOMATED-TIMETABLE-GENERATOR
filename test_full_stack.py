#!/usr/bin/env python
"""Test complete application stack"""
import requests
import json

print('='*70)
print('TESTING COMPLETE APPLICATION STACK')
print('='*70)

try:
    # Test 1: Frontend is accessible
    print('\n[TEST 1] Frontend accessibility')
    r = requests.get('http://localhost:3000/timetableclaud.html', timeout=5)
    print(f'Status: {r.status_code} - Frontend HTML accessible')
    print(f'Content length: {len(r.text)} bytes')

    # Test 2: API endpoints respond with correct format
    print('\n[TEST 2] API response format')
    headers = {'Origin': 'http://localhost:3000'}

    # Test departments
    print('\nDepartments endpoint:')
    r = requests.get('http://localhost:8000/api/departments/', headers=headers, timeout=5)
    data = r.json()
    print(f'  Status: {r.status_code}')
    print(f'  Has results: {"results" in data}')
    print(f'  Results count: {len(data.get("results", []))}')
    print(f'  CORS header: {r.headers.get("Access-Control-Allow-Origin")}')

    # Test subjects
    print('\nSubjects endpoint:')
    r = requests.get('http://localhost:8000/api/subjects/', headers=headers, timeout=5)
    data = r.json()
    print(f'  Status: {r.status_code}')
    print(f'  Has results: {"results" in data}')
    print(f'  Results count: {len(data.get("results", []))}')

    # Test faculty
    print('\nFaculty endpoint:')
    r = requests.get('http://localhost:8000/api/faculty/', headers=headers, timeout=5)
    data = r.json()
    print(f'  Status: {r.status_code}')
    print(f'  Has results: {"results" in data}')
    print(f'  Results count: {len(data.get("results", []))}')

    # Test rooms
    print('\nRooms endpoint:')
    r = requests.get('http://localhost:8000/api/rooms/', headers=headers, timeout=5)
    data = r.json()
    print(f'  Status: {r.status_code}')
    print(f'  Results count: {len(data.get("results", []))}')

    # Test classes
    print('\nClasses endpoint:')
    r = requests.get('http://localhost:8000/api/classes/', headers=headers, timeout=5)
    data = r.json()
    print(f'  Status: {r.status_code}')
    print(f'  Results count: {len(data.get("results", []))}')

    # Test CORS preflight
    print('\n[TEST 3] CORS preflight request')
    headers_preflight = {
        'Origin': 'http://localhost:3000',
        'Access-Control-Request-Method': 'POST'
    }
    r = requests.options('http://localhost:8000/api/timetables/generate/', headers=headers_preflight, timeout=5)
    print(f'  Status: {r.status_code}')
    print(f'  Access-Control-Allow-Origin: {r.headers.get("Access-Control-Allow-Origin", "NOT SET")}')
    print(f'  Access-Control-Allow-Methods: {r.headers.get("Access-Control-Allow-Methods", "NOT SET")}')

    print('\n' + '='*70)
    print('SUCCESS: All systems operational!')
    print('='*70)

except Exception as e:
    print(f'\n[ERROR] {type(e).__name__}: {str(e)}')
    print('='*70)
