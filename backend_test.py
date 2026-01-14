#!/usr/bin/env python3
"""
Backend API Testing for Sistema de Contratación Pública
Tests the user management system with authentication and authorization
"""

import requests
import json
import sys
from typing import Dict, Any, Optional

# Backend URL from environment
BACKEND_URL = "https://menu-audit-tool.preview.emergentagent.com/api"

class BackendTester:
    def __init__(self):
        self.admin_token = None
        self.user_token = None
        self.created_user_id = None
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json'
        })
    
    def log(self, message: str, level: str = "INFO"):
        """Log test messages"""
        print(f"[{level}] {message}")
    
    def make_request(self, method: str, endpoint: str, data: Dict = None, 
                    token: str = None, expected_status: int = 200) -> Dict[str, Any]:
        """Make HTTP request with error handling"""
        url = f"{BACKEND_URL}{endpoint}"
        headers = {}
        
        if token:
            headers['Authorization'] = f"Bearer {token}"
        
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, headers=headers)
            elif method.upper() == 'POST':
                response = self.session.post(url, json=data, headers=headers)
            elif method.upper() == 'PUT':
                response = self.session.put(url, json=data, headers=headers)
            elif method.upper() == 'DELETE':
                response = self.session.delete(url, headers=headers)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            self.log(f"{method} {endpoint} -> {response.status_code}")
            
            # Check if status matches expected
            if response.status_code != expected_status:
                self.log(f"Expected status {expected_status}, got {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return {"error": f"Status {response.status_code}", "response": response.text}
            
            # Try to parse JSON response
            try:
                return response.json()
            except:
                return {"raw_response": response.text}
                
        except Exception as e:
            self.log(f"Request failed: {str(e)}", "ERROR")
            return {"error": str(e)}
    
    def test_1_admin_login(self) -> bool:
        """Test Case 1: Login as Admin User"""
        self.log("=== Test 1: Admin Login ===")
        
        login_data = {
            "username": "gerencia@afinsas",
            "password": "98564132"
        }
        
        result = self.make_request("POST", "/auth/login", login_data)
        
        if "error" in result:
            self.log("❌ Admin login failed", "ERROR")
            return False
        
        if "token" not in result or "user" not in result:
            self.log("❌ Login response missing token or user", "ERROR")
            return False
        
        user = result["user"]
        if user.get("rol") != "admin":
            self.log(f"❌ Expected admin role, got: {user.get('rol')}", "ERROR")
            return False
        
        self.admin_token = result["token"]
        self.log(f"✅ Admin login successful. User: {user.get('email')}, Role: {user.get('rol')}")
        return True
    
    def test_2_verify_token(self) -> bool:
        """Test Case 2: Verify Token"""
        self.log("=== Test 2: Verify Token ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        result = self.make_request("GET", "/auth/me", token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Token verification failed", "ERROR")
            return False
        
        if result.get("rol") != "admin":
            self.log(f"❌ Expected admin role, got: {result.get('rol')}", "ERROR")
            return False
        
        self.log(f"✅ Token verification successful. User: {result.get('email')}")
        return True
    
    def test_3_list_users_admin(self) -> bool:
        """Test Case 3: List Users (Admin)"""
        self.log("=== Test 3: List Users (Admin) ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        result = self.make_request("GET", "/usuarios", token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to list users", "ERROR")
            return False
        
        if not isinstance(result, list):
            self.log("❌ Expected list of users", "ERROR")
            return False
        
        if len(result) == 0:
            self.log("❌ No users found (should at least have admin)", "ERROR")
            return False
        
        # Check if admin user exists
        admin_found = any(user.get("email") == "gerencia@afinsas" for user in result)
        if not admin_found:
            self.log("❌ Admin user not found in user list", "ERROR")
            return False
        
        self.log(f"✅ Successfully listed {len(result)} users")
        return True
    
    def test_4_create_new_user(self) -> bool:
        """Test Case 4: Create New User (Admin)"""
        self.log("=== Test 4: Create New User ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        user_data = {
            "email": "usuario1@test.com",
            "password": "test123",
            "nombre": "Usuario",
            "apellido": "Prueba",
            "rol": "usuario"
        }
        
        result = self.make_request("POST", "/usuarios", user_data, token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to create user", "ERROR")
            return False
        
        if not result.get("id"):
            self.log("❌ Created user missing ID", "ERROR")
            return False
        
        self.created_user_id = result["id"]
        
        # Verify user data
        expected_fields = ["email", "nombre", "apellido", "rol", "activo"]
        for field in expected_fields:
            if field not in result:
                self.log(f"❌ Missing field in response: {field}", "ERROR")
                return False
        
        if result["email"] != user_data["email"]:
            self.log("❌ Email mismatch in created user", "ERROR")
            return False
        
        if result["rol"] != "usuario":
            self.log("❌ Role mismatch in created user", "ERROR")
            return False
        
        self.log(f"✅ User created successfully. ID: {self.created_user_id}")
        return True
    
    def test_5_login_new_user(self) -> bool:
        """Test Case 5: Login as New User"""
        self.log("=== Test 5: Login as New User ===")
        
        login_data = {
            "username": "usuario1@test.com",
            "password": "test123"
        }
        
        result = self.make_request("POST", "/auth/login", login_data)
        
        if "error" in result:
            self.log("❌ New user login failed", "ERROR")
            return False
        
        if "token" not in result or "user" not in result:
            self.log("❌ Login response missing token or user", "ERROR")
            return False
        
        user = result["user"]
        if user.get("rol") != "usuario":
            self.log(f"❌ Expected usuario role, got: {user.get('rol')}", "ERROR")
            return False
        
        self.user_token = result["token"]
        self.log(f"✅ New user login successful. Role: {user.get('rol')}")
        return True
    
    def test_6_user_cannot_access_management(self) -> bool:
        """Test Case 6: New User Cannot Access User Management"""
        self.log("=== Test 6: User Access Restriction ===")
        
        if not self.user_token:
            self.log("❌ No user token available", "ERROR")
            return False
        
        result = self.make_request("GET", "/usuarios", token=self.user_token, expected_status=403)
        
        self.log(f"DEBUG: Result = {result}")
        
        # Check if we got 403 status (which means access was correctly denied)
        if result.get("error") and "Status 403" in str(result.get("error")):
            self.log("✅ User correctly denied access to user management (403)")
            return True
        elif "error" in result:
            self.log(f"❌ Expected 403, but got different error: {result}", "ERROR")
            return False
        else:
            self.log("❌ User should not have access to user management", "ERROR")
            return False
    
    def test_7_admin_update_user(self) -> bool:
        """Test Case 7: Admin Can Update User"""
        self.log("=== Test 7: Admin Update User ===")
        
        if not self.admin_token or not self.created_user_id:
            self.log("❌ Missing admin token or user ID", "ERROR")
            return False
        
        update_data = {
            "nombre": "Usuario Modificado"
        }
        
        result = self.make_request("PUT", f"/usuarios/{self.created_user_id}", 
                                 update_data, token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to update user", "ERROR")
            return False
        
        if result.get("nombre") != "Usuario Modificado":
            self.log("❌ User name not updated correctly", "ERROR")
            return False
        
        self.log("✅ User updated successfully")
        return True
    
    def test_8_admin_deactivate_user(self) -> bool:
        """Test Case 8: Admin Can Deactivate User"""
        self.log("=== Test 8: Admin Deactivate User ===")
        
        if not self.admin_token or not self.created_user_id:
            self.log("❌ Missing admin token or user ID", "ERROR")
            return False
        
        update_data = {
            "activo": False
        }
        
        result = self.make_request("PUT", f"/usuarios/{self.created_user_id}", 
                                 update_data, token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to deactivate user", "ERROR")
            return False
        
        if result.get("activo") != False:
            self.log("❌ User not deactivated correctly", "ERROR")
            return False
        
        self.log("✅ User deactivated successfully")
        return True
    
    def test_9_deactivated_user_cannot_login(self) -> bool:
        """Test Case 9: Deactivated User Cannot Login"""
        self.log("=== Test 9: Deactivated User Login Restriction ===")
        
        login_data = {
            "username": "usuario1@test.com",
            "password": "test123"
        }
        
        result = self.make_request("POST", "/auth/login", login_data, expected_status=401)
        
        # Check if we got 401 status (which means login was correctly denied)
        if result.get("error") and "Status 401" in str(result.get("error")):
            self.log("✅ Deactivated user correctly denied login")
            return True
        elif "error" in result:
            self.log(f"❌ Expected 401, but got different error: {result}", "ERROR")
            return False
        else:
            self.log("❌ Deactivated user should not be able to login", "ERROR")
            return False
    
    def test_10_admin_delete_user(self) -> bool:
        """Test Case 10: Admin Can Delete User"""
        self.log("=== Test 10: Admin Delete User ===")
        
        if not self.admin_token or not self.created_user_id:
            self.log("❌ Missing admin token or user ID", "ERROR")
            return False
        
        result = self.make_request("DELETE", f"/usuarios/{self.created_user_id}", 
                                 token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to delete user", "ERROR")
            return False
        
        if "message" not in result:
            self.log("❌ Delete response missing confirmation message", "ERROR")
            return False
        
        # Verify user is deleted by trying to get it
        get_result = self.make_request("GET", f"/usuarios/{self.created_user_id}", 
                                     token=self.admin_token, expected_status=404)
        
        # Check if we got 404 status (which means user was correctly deleted)
        if get_result.get("error") and "Status 404" in str(get_result.get("error")):
            self.log("✅ User deleted successfully")
            return True
        elif "error" in get_result:
            self.log(f"❌ Expected 404, but got different error: {get_result}", "ERROR")
            return False
        else:
            self.log("❌ User still exists after deletion", "ERROR")
            return False
    
    def run_all_tests(self) -> Dict[str, bool]:
        """Run all test cases"""
        self.log("🚀 Starting Backend API Tests for User Management System")
        self.log(f"Backend URL: {BACKEND_URL}")
        
        tests = [
            ("Admin Login", self.test_1_admin_login),
            ("Verify Token", self.test_2_verify_token),
            ("List Users (Admin)", self.test_3_list_users_admin),
            ("Create New User", self.test_4_create_new_user),
            ("Login New User", self.test_5_login_new_user),
            ("User Access Restriction", self.test_6_user_cannot_access_management),
            ("Admin Update User", self.test_7_admin_update_user),
            ("Admin Deactivate User", self.test_8_admin_deactivate_user),
            ("Deactivated User Login Restriction", self.test_9_deactivated_user_cannot_login),
            ("Admin Delete User", self.test_10_admin_delete_user)
        ]
        
        results = {}
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            try:
                result = test_func()
                results[test_name] = result
                if result:
                    passed += 1
                print()  # Add spacing between tests
            except Exception as e:
                self.log(f"❌ Test '{test_name}' crashed: {str(e)}", "ERROR")
                results[test_name] = False
                print()
        
        # Summary
        self.log("=" * 50)
        self.log("🏁 TEST SUMMARY")
        self.log("=" * 50)
        
        for test_name, result in results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            self.log(f"{status} - {test_name}")
        
        self.log(f"\nOverall: {passed}/{total} tests passed")
        
        if passed == total:
            self.log("🎉 All tests passed! User management system is working correctly.")
        else:
            self.log(f"⚠️  {total - passed} test(s) failed. Please check the issues above.")
        
        return results

def main():
    """Main test runner"""
    tester = BackendTester()
    results = tester.run_all_tests()
    
    # Exit with error code if any tests failed
    if not all(results.values()):
        sys.exit(1)
    
    sys.exit(0)

if __name__ == "__main__":
    main()