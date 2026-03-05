#!/usr/bin/env python
"""Test CORS headers from Django API"""
import requests

print("Testing CORS configuration...")
print("=" * 60)

# Test 1: Request without Origin header
print("\n[TEST 1] GET / without Origin header")
r = requests.get('http://localhost:8000/api', timeout=5)
print(f"Status: {r.status_code}")
cors_origin = r.headers.get('Access-Control-Allow-Origin', 'NOT SET')
print(f"Access-Control-Allow-Origin: {cors_origin}")

# Test 2: Request with Origin header from localhost:3000
print("\n[TEST 2] GET / with Origin: http://localhost:3000")
headers = {'Origin': 'http://localhost:3000'}
r = requests.get('http://localhost:8000/api', headers=headers, timeout=5)
print(f"Status: {r.status_code}")
cors_origin = r.headers.get('Access-Control-Allow-Origin', 'NOT SET')
print(f"Access-Control-Allow-Origin: {cors_origin}")
cors_creds = r.headers.get('Access-Control-Allow-Credentials', 'NOT SET')
print(f"Access-Control-Allow-Credentials: {cors_creds}")

# Test 3: OPTIONS preflight request
print("\n[TEST 3] OPTIONS / (preflight)")
headers = {
    'Origin': 'http://localhost:3000',
    'Access-Control-Request-Method': 'POST'
}
r = requests.options('http://localhost:8000/api', headers=headers, timeout=5)
print(f"Status: {r.status_code}")
cors_origin = r.headers.get('Access-Control-Allow-Origin', 'NOT SET')
print(f"Access-Control-Allow-Origin: {cors_origin}")
cors_methods = r.headers.get('Access-Control-Allow-Methods', 'NOT SET')
print(f"Access-Control-Allow-Methods: {cors_methods}")

# Test 4: Test /departments/ endpoint
print("\n[TEST 4] GET /departments/ with Origin")
headers = {'Origin': 'http://localhost:3000'}
r = requests.get('http://localhost:8000/api/departments/', headers=headers, timeout=5)
print(f"Status: {r.status_code}")
cors_origin = r.headers.get('Access-Control-Allow-Origin', 'NOT SET')
print(f"Access-Control-Allow-Origin: {cors_origin}")

print("\n" + "=" * 60)
