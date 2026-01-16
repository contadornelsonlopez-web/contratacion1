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
BACKEND_URL = "https://title-page-verify.preview.emergentagent.com/api"

class BackendTester:
    def __init__(self):
        self.admin_token = None
        self.user_token = None
        self.created_user_id = None
        self.entidad_id = None
        self.vigencia_id = None
        self.proceso_id = None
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
        
        # If we got the expected 403 status, the result will contain the error detail
        if "detail" in result and "administrador" in result["detail"]:
            self.log("✅ User correctly denied access to user management (403)")
            return True
        elif result.get("error") and "Status 403" in str(result.get("error")):
            self.log("✅ User correctly denied access to user management (403)")
            return True
        else:
            self.log(f"❌ Unexpected response: {result}", "ERROR")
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
        
        # If we got the expected 401 status, the result will contain the error detail
        if "detail" in result and "desactivado" in result["detail"]:
            self.log("✅ Deactivated user correctly denied login")
            return True
        elif result.get("error") and "Status 401" in str(result.get("error")):
            self.log("✅ Deactivated user correctly denied login")
            return True
        else:
            self.log(f"❌ Unexpected response: {result}", "ERROR")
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
        
        # If we got the expected 404 status, the result will contain the error detail
        if "detail" in get_result and "no encontrado" in get_result["detail"]:
            self.log("✅ User deleted successfully")
            return True
        elif get_result.get("error") and "Status 404" in str(get_result.get("error")):
            self.log("✅ User deleted successfully")
            return True
        else:
            self.log(f"❌ Unexpected response: {get_result}", "ERROR")
            return False
    
    def test_11_create_entidad(self) -> bool:
        """Test Case 11: Create Test Entidad"""
        self.log("=== Test 11: Create Test Entidad ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        # First try to get existing entidades
        result = self.make_request("GET", "/entidades", token=self.admin_token)
        if "error" not in result and isinstance(result, list):
            # Look for existing test entidad
            for entidad in result:
                if entidad.get("nit") == "900123456-7":
                    self.entidad_id = entidad["id"]
                    self.log(f"✅ Using existing entidad. ID: {self.entidad_id}")
                    return True
        
        entidad_data = {
            "nombre": "Institución Educativa Test",
            "nit": "900123456-7",
            "municipio": "Bogotá",
            "direccion": "Calle 123 #45-67",
            "telefono": "3001234567",
            "correo": "test@institucion.edu.co",
            "rector_nombre": "Juan Carlos Pérez",
            "rector_cedula": "12345678"
        }
        
        result = self.make_request("POST", "/entidades", entidad_data, token=self.admin_token)
        
        if "error" in result:
            # Check if entidad already exists
            if "ya existe" in str(result.get("response", "")):
                # Get the existing entidad
                get_result = self.make_request("GET", "/entidades", token=self.admin_token)
                if "error" not in get_result and isinstance(get_result, list):
                    for entidad in get_result:
                        if entidad.get("nit") == "900123456-7":
                            self.entidad_id = entidad["id"]
                            self.log(f"✅ Using existing entidad. ID: {self.entidad_id}")
                            return True
            self.log("❌ Failed to create or find entidad", "ERROR")
            return False
        
        if not result.get("id"):
            self.log("❌ Created entidad missing ID", "ERROR")
            return False
        
        self.entidad_id = result["id"]
        self.log(f"✅ Entidad created successfully. ID: {self.entidad_id}")
        return True
    
    def test_12_create_vigencia(self) -> bool:
        """Test Case 12: Create Test Vigencia"""
        self.log("=== Test 12: Create Test Vigencia ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        vigencia_data = {
            "anio": 2025,
            "descripcion": "Vigencia fiscal 2025",
            "activa": True
        }
        
        result = self.make_request("POST", "/vigencias", vigencia_data, token=self.admin_token)
        
        if "error" in result:
            # Check if vigencia already exists
            if "ya existe" in str(result.get("response", "")):
                self.log("✅ Vigencia 2025 already exists")
                return True
            self.log("❌ Failed to create vigencia", "ERROR")
            return False
        
        if not result.get("id"):
            self.log("❌ Created vigencia missing ID", "ERROR")
            return False
        
        self.vigencia_id = result["id"]
        self.log(f"✅ Vigencia created successfully. ID: {self.vigencia_id}")
        return True
    
    def test_13_create_proceso(self) -> bool:
        """Test Case 13: Create Test Proceso"""
        self.log("=== Test 13: Create Test Proceso ===")
        
        if not self.admin_token or not hasattr(self, 'entidad_id'):
            self.log("❌ Missing admin token or entidad ID", "ERROR")
            return False
        
        proceso_data = {
            "vigencia": "2025",
            "entidad_id": self.entidad_id,
            "objeto_contrato": "Suministro de material educativo para pruebas",
            "tipo_contrato": "Suministro",
            "valor_presupuestado": 5000000,
            "cdp_numero": "CDP-2025-001",
            "plazo_dias": 30,
            "fecha_apertura": "2025-01-15",
            "fecha_cierre": "2025-01-25",
            "items": [
                {
                    "descripcion": "Cuadernos universitarios",
                    "cantidad": 100,
                    "unidad": "Unidad",
                    "valor_unitario": 5000,
                    "valor_total": 500000
                },
                {
                    "descripcion": "Lápices HB",
                    "cantidad": 200,
                    "unidad": "Unidad", 
                    "valor_unitario": 1500,
                    "valor_total": 300000
                }
            ]
        }
        
        result = self.make_request("POST", "/procesos", proceso_data, token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to create proceso", "ERROR")
            return False
        
        if not result.get("id"):
            self.log("❌ Created proceso missing ID", "ERROR")
            return False
        
        self.proceso_id = result["id"]
        self.log(f"✅ Proceso created successfully. ID: {self.proceso_id}")
        return True
    
    def test_14_update_proceso(self) -> bool:
        """Test Case 14: Update Proceso (PUT /api/procesos/{id})"""
        self.log("=== Test 14: Update Proceso ===")
        
        if not self.admin_token or not hasattr(self, 'proceso_id'):
            self.log("❌ Missing admin token or proceso ID", "ERROR")
            return False
        
        # First verify the proceso is in borrador status
        get_result = self.make_request("GET", f"/procesos/{self.proceso_id}", token=self.admin_token)
        if "error" in get_result:
            self.log("❌ Failed to get proceso for verification", "ERROR")
            return False
        
        if get_result.get("estado") != "borrador":
            self.log(f"❌ Proceso not in borrador status: {get_result.get('estado')}", "ERROR")
            return False
        
        # Update proceso fields
        update_data = {
            "objeto_contrato": "Suministro de material educativo actualizado para pruebas",
            "valor_presupuestado": 6000000,
            "plazo_dias": 45,
            "items": [
                {
                    "descripcion": "Cuadernos universitarios premium",
                    "cantidad": 150,
                    "unidad": "Unidad",
                    "valor_unitario": 6000,
                    "valor_total": 900000
                },
                {
                    "descripcion": "Lápices HB de alta calidad",
                    "cantidad": 300,
                    "unidad": "Unidad",
                    "valor_unitario": 2000,
                    "valor_total": 600000
                }
            ]
        }
        
        result = self.make_request("PUT", f"/procesos/{self.proceso_id}", update_data, token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to update proceso", "ERROR")
            return False
        
        # Verify the changes persisted
        if result.get("objeto_contrato") != update_data["objeto_contrato"]:
            self.log("❌ Objeto contrato not updated correctly", "ERROR")
            return False
        
        if result.get("valor_presupuestado") != update_data["valor_presupuestado"]:
            self.log("❌ Valor presupuestado not updated correctly", "ERROR")
            return False
        
        if result.get("plazo_dias") != update_data["plazo_dias"]:
            self.log("❌ Plazo dias not updated correctly", "ERROR")
            return False
        
        self.log("✅ Proceso updated successfully and changes persisted")
        return True
    
    def test_pdf_generation_for_format(self, formato_id: int, formato_name: str) -> bool:
        """Test PDF generation for a specific format"""
        self.log(f"=== Testing PDF Generation for Formato {formato_id} ({formato_name}) ===")
        
        if not self.admin_token or not hasattr(self, 'proceso_id'):
            self.log("❌ Missing admin token or proceso ID", "ERROR")
            return False
        
        # Make request to PDF endpoint
        url = f"{BACKEND_URL}/procesos/{self.proceso_id}/formato/{formato_id}/pdf"
        headers = {'Authorization': f"Bearer {self.admin_token}"}
        
        try:
            response = self.session.get(url, headers=headers)
            self.log(f"GET /procesos/{self.proceso_id}/formato/{formato_id}/pdf -> {response.status_code}")
            
            if response.status_code != 200:
                self.log(f"❌ PDF generation failed with status {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return False
            
            # Check if response is actually a PDF
            content_type = response.headers.get('content-type', '')
            if 'application/pdf' not in content_type:
                self.log(f"❌ Response is not a PDF. Content-Type: {content_type}", "ERROR")
                return False
            
            # Check if PDF content is not empty
            if len(response.content) == 0:
                self.log("❌ PDF content is empty", "ERROR")
                return False
            
            # Check PDF magic bytes
            if not response.content.startswith(b'%PDF'):
                self.log("❌ Response does not contain valid PDF content", "ERROR")
                return False
            
            # Save PDF for inspection (optional)
            try:
                with open(f'/tmp/test_formato_{formato_id}.pdf', 'wb') as f:
                    f.write(response.content)
                self.log(f"📄 PDF saved to /tmp/test_formato_{formato_id}.pdf for inspection")
            except:
                pass
            
            # Test HTML version to verify headers/footers structure
            html_url = f"{BACKEND_URL}/procesos/{self.proceso_id}/formato/{formato_id}/html"
            html_response = self.session.get(html_url, headers=headers)
            
            if html_response.status_code == 200:
                html_content = html_response.text
                
                # Check for header elements
                header_checks = [
                    'encabezado-running',  # Running header class
                    '@top-center',         # CSS for header positioning
                ]
                
                # Check for footer elements
                footer_checks = [
                    '@bottom-center',      # CSS for footer positioning
                    'counter(page)',       # Page counter
                    'Página',              # Page text in Spanish
                ]
                
                missing_elements = []
                
                for check in header_checks:
                    if check not in html_content:
                        missing_elements.append(f"Header element: {check}")
                
                for check in footer_checks:
                    if check not in html_content:
                        missing_elements.append(f"Footer element: {check}")
                
                if missing_elements:
                    self.log("⚠️  Some header/footer elements may be missing:", "WARNING")
                    for element in missing_elements:
                        self.log(f"   - {element}", "WARNING")
                else:
                    self.log("✅ Header and footer elements found in HTML template")
            
            self.log(f"✅ PDF generated successfully for Formato {formato_id}. Size: {len(response.content)} bytes")
            return True
            
        except Exception as e:
            self.log(f"❌ PDF generation request failed: {str(e)}", "ERROR")
            return False

    def test_15_pdf_generation_formato_1(self) -> bool:
        """Test Case 15: PDF Generation for Formato 1 (Estudios Previos)"""
        return self.test_pdf_generation_for_format(1, "Estudios Previos")

    def test_16_pdf_generation_formato_2(self) -> bool:
        """Test Case 16: PDF Generation for Formato 2 (Invitación Pública)"""
        return self.test_pdf_generation_for_format(2, "Invitación Pública")

    def test_17_pdf_generation_formato_3(self) -> bool:
        """Test Case 17: PDF Generation for Formato 3 (Pliego de Condiciones)"""
        return self.test_pdf_generation_for_format(3, "Pliego de Condiciones")

    def test_18_pdf_generation_formato_15(self) -> bool:
        """Test Case 18: PDF Generation for Formato 15 (Contrato)"""
        return self.test_pdf_generation_for_format(15, "Contrato")

    def test_19_get_existing_proceso_or_create(self) -> bool:
        """Test Case 19: Get Existing Proceso or Create New One"""
        self.log("=== Test 19: Get Existing Proceso or Create New One ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        # First try to get existing procesos
        result = self.make_request("GET", "/procesos", token=self.admin_token)
        
        if "error" not in result and isinstance(result, list) and len(result) > 0:
            # Use the first existing proceso
            self.proceso_id = result[0]["id"]
            self.log(f"✅ Using existing proceso. ID: {self.proceso_id}")
            self.log(f"   Proceso: {result[0].get('numero_proceso', 'N/A')}")
            self.log(f"   Objeto: {result[0].get('objeto_contrato', 'N/A')}")
            return True
        
        # If no existing procesos, create one (this should already be handled by test_13)
        if hasattr(self, 'proceso_id') and self.proceso_id:
            self.log(f"✅ Using previously created proceso. ID: {self.proceso_id}")
            return True
        
        self.log("❌ No existing procesos found and no proceso created", "ERROR")
        return False

    def test_20_verify_all_24_formatos_available(self) -> bool:
        """Test Case 20: Verify All 24 Formatos Are Available"""
        self.log("=== Test 20: Verify All 24 Formatos Are Available ===")
        
        if not self.admin_token or not hasattr(self, 'proceso_id'):
            self.log("❌ Missing admin token or proceso ID", "ERROR")
            return False
        
        result = self.make_request("GET", f"/procesos/{self.proceso_id}/formatos", token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to get formatos for proceso", "ERROR")
            return False
        
        if "formatos" not in result:
            self.log("❌ Response missing formatos field", "ERROR")
            return False
        
        formatos = result["formatos"]
        
        if not isinstance(formatos, list):
            self.log("❌ Formatos is not a list", "ERROR")
            return False
        
        if len(formatos) != 24:
            self.log(f"❌ Expected 24 formatos, got {len(formatos)}", "ERROR")
            return False
        
        # Check that all formatos have disponible: true
        unavailable_formatos = []
        for formato in formatos:
            if not formato.get("disponible", False):
                unavailable_formatos.append(formato.get("id", "unknown"))
        
        if unavailable_formatos:
            self.log(f"❌ Found {len(unavailable_formatos)} unavailable formatos: {unavailable_formatos}", "ERROR")
            return False
        
        self.log("✅ All 24 formatos are available (disponible: true)")
        return True

    def test_21_change_proceso_status_to_definitivo(self) -> bool:
        """Test Case 21: Change Proceso Status to 'definitivo'"""
        self.log("=== Test 21: Change Proceso Status to 'definitivo' ===")
        
        if not self.admin_token or not hasattr(self, 'proceso_id'):
            self.log("❌ Missing admin token or proceso ID", "ERROR")
            return False
        
        # First get current proceso status
        get_result = self.make_request("GET", f"/procesos/{self.proceso_id}", token=self.admin_token)
        if "error" in get_result:
            self.log("❌ Failed to get current proceso status", "ERROR")
            return False
        
        current_status = get_result.get("estado", "unknown")
        self.log(f"Current proceso status: {current_status}")
        
        # Update status to definitivo
        update_data = {
            "estado": "definitivo"
        }
        
        result = self.make_request("PUT", f"/procesos/{self.proceso_id}", update_data, token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to update proceso status", "ERROR")
            return False
        
        # Verify the status was updated
        if result.get("estado") != "definitivo":
            self.log(f"❌ Status not updated correctly. Expected 'definitivo', got '{result.get('estado')}'", "ERROR")
            return False
        
        self.log("✅ Proceso status successfully changed to 'definitivo'")
        return True

    def test_22_pdf_generation_formato_15_after_status_change(self) -> bool:
        """Test Case 22: PDF Generation for Formato 15 After Status Change"""
        return self.test_pdf_generation_for_format(15, "Contrato (after status change)")

    def test_23_pdf_generation_formato_21_after_status_change(self) -> bool:
        """Test Case 23: PDF Generation for Formato 21 After Status Change"""
        return self.test_pdf_generation_for_format(21, "Acta de Liquidación (after status change)")

    def test_24_download_plantilla_personas_naturales(self) -> bool:
        """Test Case 24: Download Excel Template for Personas Naturales"""
        self.log("=== Test 24: Download Excel Template - Personas Naturales ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        url = f"{BACKEND_URL}/import/plantilla/personas-naturales"
        headers = {'Authorization': f"Bearer {self.admin_token}"}
        
        try:
            response = self.session.get(url, headers=headers)
            self.log(f"GET /import/plantilla/personas-naturales -> {response.status_code}")
            
            if response.status_code != 200:
                self.log(f"❌ Template download failed with status {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return False
            
            # Check Content-Type
            content_type = response.headers.get('content-type', '')
            expected_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            if expected_type not in content_type:
                self.log(f"❌ Invalid Content-Type. Expected: {expected_type}, Got: {content_type}", "ERROR")
                return False
            
            # Check if content is not empty
            if len(response.content) == 0:
                self.log("❌ Template content is empty", "ERROR")
                return False
            
            # Save template for testing import
            try:
                with open('/tmp/plantilla_personas_naturales.xlsx', 'wb') as f:
                    f.write(response.content)
                self.log("📄 Template saved to /tmp/plantilla_personas_naturales.xlsx")
            except Exception as e:
                self.log(f"⚠️  Could not save template: {str(e)}", "WARNING")
            
            self.log(f"✅ Personas Naturales template downloaded successfully. Size: {len(response.content)} bytes")
            return True
            
        except Exception as e:
            self.log(f"❌ Template download request failed: {str(e)}", "ERROR")
            return False

    def test_25_download_plantilla_personas_juridicas(self) -> bool:
        """Test Case 25: Download Excel Template for Personas Jurídicas"""
        self.log("=== Test 25: Download Excel Template - Personas Jurídicas ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        url = f"{BACKEND_URL}/import/plantilla/personas-juridicas"
        headers = {'Authorization': f"Bearer {self.admin_token}"}
        
        try:
            response = self.session.get(url, headers=headers)
            self.log(f"GET /import/plantilla/personas-juridicas -> {response.status_code}")
            
            if response.status_code != 200:
                self.log(f"❌ Template download failed with status {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return False
            
            # Check Content-Type
            content_type = response.headers.get('content-type', '')
            expected_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            if expected_type not in content_type:
                self.log(f"❌ Invalid Content-Type. Expected: {expected_type}, Got: {content_type}", "ERROR")
                return False
            
            # Check if content is not empty
            if len(response.content) == 0:
                self.log("❌ Template content is empty", "ERROR")
                return False
            
            # Save template for testing import
            try:
                with open('/tmp/plantilla_personas_juridicas.xlsx', 'wb') as f:
                    f.write(response.content)
                self.log("📄 Template saved to /tmp/plantilla_personas_juridicas.xlsx")
            except Exception as e:
                self.log(f"⚠️  Could not save template: {str(e)}", "WARNING")
            
            self.log(f"✅ Personas Jurídicas template downloaded successfully. Size: {len(response.content)} bytes")
            return True
            
        except Exception as e:
            self.log(f"❌ Template download request failed: {str(e)}", "ERROR")
            return False

    def test_26_download_plantilla_entidades(self) -> bool:
        """Test Case 26: Download Excel Template for Entidades"""
        self.log("=== Test 26: Download Excel Template - Entidades ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        url = f"{BACKEND_URL}/import/plantilla/entidades"
        headers = {'Authorization': f"Bearer {self.admin_token}"}
        
        try:
            response = self.session.get(url, headers=headers)
            self.log(f"GET /import/plantilla/entidades -> {response.status_code}")
            
            if response.status_code != 200:
                self.log(f"❌ Template download failed with status {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return False
            
            # Check Content-Type
            content_type = response.headers.get('content-type', '')
            expected_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            if expected_type not in content_type:
                self.log(f"❌ Invalid Content-Type. Expected: {expected_type}, Got: {content_type}", "ERROR")
                return False
            
            # Check if content is not empty
            if len(response.content) == 0:
                self.log("❌ Template content is empty", "ERROR")
                return False
            
            # Save template for testing import
            try:
                with open('/tmp/plantilla_entidades.xlsx', 'wb') as f:
                    f.write(response.content)
                self.log("📄 Template saved to /tmp/plantilla_entidades.xlsx")
            except Exception as e:
                self.log(f"⚠️  Could not save template: {str(e)}", "WARNING")
            
            self.log(f"✅ Entidades template downloaded successfully. Size: {len(response.content)} bytes")
            return True
            
        except Exception as e:
            self.log(f"❌ Template download request failed: {str(e)}", "ERROR")
            return False

    def test_27_import_personas_naturales(self) -> bool:
        """Test Case 27: Import Personas Naturales from Excel"""
        self.log("=== Test 27: Import Personas Naturales from Excel ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        # Check if template file exists
        import os
        template_path = '/tmp/plantilla_personas_naturales.xlsx'
        if not os.path.exists(template_path):
            self.log("❌ Template file not found. Download template first.", "ERROR")
            return False
        
        url = f"{BACKEND_URL}/import/personas-naturales"
        
        try:
            with open(template_path, 'rb') as f:
                files = {'file': ('plantilla_personas_naturales.xlsx', f, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')}
                headers = {'Authorization': f"Bearer {self.admin_token}"}
                # Remove Content-Type header to let requests set it automatically for multipart
                response = requests.post(url, files=files, headers=headers)
            
            self.log(f"POST /import/personas-naturales -> {response.status_code}")
            
            if response.status_code != 200:
                self.log(f"❌ Import failed with status {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return False
            
            # Parse response
            try:
                result = response.json()
            except:
                self.log("❌ Could not parse JSON response", "ERROR")
                return False
            
            # Check import results
            imported = result.get('imported', 0)
            skipped = result.get('skipped', 0)
            errors = result.get('errors', [])
            
            self.log(f"Import results: {imported} imported, {skipped} skipped")
            if errors:
                self.log(f"Errors: {errors}", "WARNING")
            
            # Verify at least some records were processed
            if imported == 0 and skipped == 0:
                self.log("❌ No records were processed", "ERROR")
                return False
            
            self.log(f"✅ Personas Naturales import completed successfully")
            return True
            
        except Exception as e:
            self.log(f"❌ Import request failed: {str(e)}", "ERROR")
            return False

    def test_28_import_personas_juridicas(self) -> bool:
        """Test Case 28: Import Personas Jurídicas from Excel"""
        self.log("=== Test 28: Import Personas Jurídicas from Excel ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        # Check if template file exists
        import os
        template_path = '/tmp/plantilla_personas_juridicas.xlsx'
        if not os.path.exists(template_path):
            self.log("❌ Template file not found. Download template first.", "ERROR")
            return False
        
        url = f"{BACKEND_URL}/import/personas-juridicas"
        
        try:
            with open(template_path, 'rb') as f:
                files = {'file': ('plantilla_personas_juridicas.xlsx', f, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')}
                headers = {'Authorization': f"Bearer {self.admin_token}"}
                response = requests.post(url, files=files, headers=headers)
            
            self.log(f"POST /import/personas-juridicas -> {response.status_code}")
            
            if response.status_code != 200:
                self.log(f"❌ Import failed with status {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return False
            
            # Parse response
            try:
                result = response.json()
            except:
                self.log("❌ Could not parse JSON response", "ERROR")
                return False
            
            # Check import results
            imported = result.get('imported', 0)
            skipped = result.get('skipped', 0)
            errors = result.get('errors', [])
            
            self.log(f"Import results: {imported} imported, {skipped} skipped")
            if errors:
                self.log(f"Errors: {errors}", "WARNING")
            
            # Verify at least some records were processed
            if imported == 0 and skipped == 0:
                self.log("❌ No records were processed", "ERROR")
                return False
            
            self.log(f"✅ Personas Jurídicas import completed successfully")
            return True
            
        except Exception as e:
            self.log(f"❌ Import request failed: {str(e)}", "ERROR")
            return False

    def test_29_import_entidades(self) -> bool:
        """Test Case 29: Import Entidades from Excel"""
        self.log("=== Test 29: Import Entidades from Excel ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        # Check if template file exists
        import os
        template_path = '/tmp/plantilla_entidades.xlsx'
        if not os.path.exists(template_path):
            self.log("❌ Template file not found. Download template first.", "ERROR")
            return False
        
        url = f"{BACKEND_URL}/import/entidades"
        
        try:
            with open(template_path, 'rb') as f:
                files = {'file': ('plantilla_entidades.xlsx', f, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')}
                headers = {'Authorization': f"Bearer {self.admin_token}"}
                response = requests.post(url, files=files, headers=headers)
            
            self.log(f"POST /import/entidades -> {response.status_code}")
            
            if response.status_code != 200:
                self.log(f"❌ Import failed with status {response.status_code}", "ERROR")
                if response.text:
                    self.log(f"Response: {response.text}", "ERROR")
                return False
            
            # Parse response
            try:
                result = response.json()
            except:
                self.log("❌ Could not parse JSON response", "ERROR")
                return False
            
            # Check import results
            imported = result.get('imported', 0)
            skipped = result.get('skipped', 0)
            errors = result.get('errors', [])
            
            self.log(f"Import results: {imported} imported, {skipped} skipped")
            if errors:
                self.log(f"Errors: {errors}", "WARNING")
            
            # Verify at least some records were processed
            if imported == 0 and skipped == 0:
                self.log("❌ No records were processed", "ERROR")
                return False
            
            self.log(f"✅ Entidades import completed successfully")
            return True
            
        except Exception as e:
            self.log(f"❌ Import request failed: {str(e)}", "ERROR")
            return False

    def test_30_create_test_providers(self) -> bool:
        """Test Case 30: Create Test Providers for Offers"""
        self.log("=== Test 30: Create Test Providers for Offers ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        # Create 3 test providers (2 natural, 1 juridica)
        providers_data = [
            {
                "type": "natural",
                "endpoint": "/personas-naturales",
                "data": {
                    "nombres": "Carlos Eduardo",
                    "apellidos": "Martínez López",
                    "cedula": "1234567890",
                    "direccion": "Calle 50 #25-30",
                    "telefono": "3001234567",
                    "correo": "carlos.martinez@email.com"
                }
            },
            {
                "type": "natural", 
                "endpoint": "/personas-naturales",
                "data": {
                    "nombres": "María Elena",
                    "apellidos": "García Rodríguez",
                    "cedula": "0987654321",
                    "direccion": "Carrera 15 #40-20",
                    "telefono": "3109876543",
                    "correo": "maria.garcia@email.com"
                }
            },
            {
                "type": "juridica",
                "endpoint": "/personas-juridicas", 
                "data": {
                    "razon_social": "Suministros Educativos S.A.S",
                    "identificacion": "900123456-1",
                    "direccion": "Av. Principal #100-50",
                    "telefono": "6011234567",
                    "correo": "ventas@suministros.com",
                    "representante_legal_nombre": "Pedro Antonio Gómez",
                    "representante_legal_cedula": "11223344"
                }
            }
        ]
        
        self.test_providers = []
        
        for i, provider in enumerate(providers_data):
            try:
                # Check if provider already exists
                if provider["type"] == "natural":
                    existing = self.make_request("GET", "/personas-naturales", token=self.admin_token)
                    if "error" not in existing and isinstance(existing, list):
                        for p in existing:
                            if p.get("cedula") == provider["data"]["cedula"]:
                                self.test_providers.append({
                                    "id": p["id"],
                                    "tipo": "natural",
                                    "documento": p["cedula"],
                                    "nombre": f"{p['nombres']} {p['apellidos']}"
                                })
                                self.log(f"✅ Using existing natural provider: {p['nombres']} {p['apellidos']}")
                                continue
                else:
                    existing = self.make_request("GET", "/personas-juridicas", token=self.admin_token)
                    if "error" not in existing and isinstance(existing, list):
                        for p in existing:
                            if p.get("identificacion") == provider["data"]["identificacion"]:
                                self.test_providers.append({
                                    "id": p["id"],
                                    "tipo": "juridica",
                                    "documento": p["identificacion"],
                                    "nombre": p["razon_social"]
                                })
                                self.log(f"✅ Using existing juridica provider: {p['razon_social']}")
                                continue
                
                # Create new provider if not exists
                result = self.make_request("POST", provider["endpoint"], provider["data"], token=self.admin_token)
                
                if "error" in result:
                    # If already exists, try to find it
                    if "ya existe" in str(result.get("response", "")):
                        self.log(f"Provider {i+1} already exists, continuing...")
                        continue
                    else:
                        self.log(f"❌ Failed to create provider {i+1}: {result}", "ERROR")
                        return False
                
                # Store provider info for offers
                if provider["type"] == "natural":
                    self.test_providers.append({
                        "id": result["id"],
                        "tipo": "natural",
                        "documento": result["cedula"],
                        "nombre": f"{result['nombres']} {result['apellidos']}"
                    })
                else:
                    self.test_providers.append({
                        "id": result["id"],
                        "tipo": "juridica", 
                        "documento": result["identificacion"],
                        "nombre": result["razon_social"]
                    })
                
                self.log(f"✅ Provider {i+1} created successfully")
                
            except Exception as e:
                self.log(f"❌ Error creating provider {i+1}: {str(e)}", "ERROR")
                return False
        
        if len(self.test_providers) < 3:
            self.log(f"❌ Only {len(self.test_providers)} providers available, need at least 3", "ERROR")
            return False
        
        self.log(f"✅ {len(self.test_providers)} test providers ready for offers")
        return True

    def test_31_get_first_existing_proceso(self) -> bool:
        """Test Case 31: Get First Existing Proceso"""
        self.log("=== Test 31: Get First Existing Proceso ===")
        
        if not self.admin_token:
            self.log("❌ No admin token available", "ERROR")
            return False
        
        # Get existing procesos
        result = self.make_request("GET", "/procesos", token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to get procesos", "ERROR")
            return False
        
        if not isinstance(result, list) or len(result) == 0:
            self.log("❌ No existing procesos found", "ERROR")
            return False
        
        # Use the first proceso
        self.proceso_id = result[0]["id"]
        proceso_info = result[0]
        
        self.log(f"✅ Using existing proceso:")
        self.log(f"   ID: {self.proceso_id}")
        self.log(f"   Número: {proceso_info.get('numero_proceso', 'N/A')}")
        self.log(f"   Objeto: {proceso_info.get('objeto_contrato', 'N/A')}")
        self.log(f"   Estado: {proceso_info.get('estado', 'N/A')}")
        
        # Check current offers
        current_offers = proceso_info.get('ofertas', [])
        self.log(f"   Ofertas actuales: {len(current_offers)}")
        
        return True

    def test_32_add_multiple_offers_to_proceso(self) -> bool:
        """Test Case 32: Add 3 Different Offers to Proceso"""
        self.log("=== Test 32: Add 3 Different Offers to Proceso ===")
        
        if not self.admin_token or not hasattr(self, 'proceso_id') or not hasattr(self, 'test_providers'):
            self.log("❌ Missing admin token, proceso ID, or test providers", "ERROR")
            return False
        
        if len(self.test_providers) < 3:
            self.log(f"❌ Need at least 3 providers, only have {len(self.test_providers)}", "ERROR")
            return False
        
        # Create 3 different offers
        ofertas = []
        valores_ofertados = [4500000, 4800000, 5200000]  # Different bid amounts
        calificaciones = [85, 92, 78]  # Different scores
        observaciones = [
            "Oferta competitiva con buena calidad",
            "Excelente propuesta técnica y económica", 
            "Propuesta básica que cumple requisitos"
        ]
        
        for i in range(3):
            provider = self.test_providers[i]
            oferta = {
                "proveedor_id": provider["id"],
                "proveedor_tipo": provider["tipo"],
                "proveedor_documento": provider["documento"],
                "proveedor_nombre": provider["nombre"],
                "valor_ofertado": valores_ofertados[i],
                "calificacion": calificaciones[i],
                "cumple_requisitos": True,
                "observaciones": observaciones[i]
            }
            ofertas.append(oferta)
            
            self.log(f"Oferta {i+1}:")
            self.log(f"   Proveedor: {provider['nombre']} ({provider['tipo']})")
            self.log(f"   Documento: {provider['documento']}")
            self.log(f"   Valor: ${valores_ofertados[i]:,}")
            self.log(f"   Calificación: {calificaciones[i]}%")
        
        # Send PUT request with offers array
        update_data = {
            "ofertas": ofertas
        }
        
        result = self.make_request("PUT", f"/procesos/{self.proceso_id}", update_data, token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to add offers to proceso", "ERROR")
            return False
        
        # Verify offers were added
        updated_offers = result.get('ofertas', [])
        if len(updated_offers) != 3:
            self.log(f"❌ Expected 3 offers, got {len(updated_offers)}", "ERROR")
            return False
        
        # Verify offer details
        for i, oferta in enumerate(updated_offers):
            expected = ofertas[i]
            if oferta.get('proveedor_id') != expected['proveedor_id']:
                self.log(f"❌ Offer {i+1} proveedor_id mismatch", "ERROR")
                return False
            if oferta.get('valor_ofertado') != expected['valor_ofertado']:
                self.log(f"❌ Offer {i+1} valor_ofertado mismatch", "ERROR")
                return False
            if oferta.get('calificacion') != expected['calificacion']:
                self.log(f"❌ Offer {i+1} calificacion mismatch", "ERROR")
                return False
        
        self.log("✅ All 3 offers added successfully to proceso")
        return True

    def test_33_verify_offers_persisted(self) -> bool:
        """Test Case 33: Verify Offers Were Saved Correctly"""
        self.log("=== Test 33: Verify Offers Were Saved Correctly ===")
        
        if not self.admin_token or not hasattr(self, 'proceso_id'):
            self.log("❌ Missing admin token or proceso ID", "ERROR")
            return False
        
        # Get the proceso again to verify persistence
        result = self.make_request("GET", f"/procesos/{self.proceso_id}", token=self.admin_token)
        
        if "error" in result:
            self.log("❌ Failed to get proceso for verification", "ERROR")
            return False
        
        # Check offers
        ofertas = result.get('ofertas', [])
        
        if len(ofertas) != 3:
            self.log(f"❌ Expected 3 offers, found {len(ofertas)}", "ERROR")
            return False
        
        # Verify each offer has required fields
        required_fields = ['proveedor_id', 'proveedor_tipo', 'proveedor_documento', 
                          'proveedor_nombre', 'valor_ofertado', 'calificacion', 
                          'cumple_requisitos', 'observaciones']
        
        for i, oferta in enumerate(ofertas):
            self.log(f"Verificando oferta {i+1}:")
            self.log(f"   Proveedor: {oferta.get('proveedor_nombre')} ({oferta.get('proveedor_tipo')})")
            self.log(f"   Documento: {oferta.get('proveedor_documento')}")
            self.log(f"   Valor: ${oferta.get('valor_ofertado', 0):,}")
            self.log(f"   Calificación: {oferta.get('calificacion')}%")
            self.log(f"   Cumple requisitos: {oferta.get('cumple_requisitos')}")
            
            # Check all required fields are present
            missing_fields = []
            for field in required_fields:
                if field not in oferta:
                    missing_fields.append(field)
            
            if missing_fields:
                self.log(f"❌ Offer {i+1} missing fields: {missing_fields}", "ERROR")
                return False
        
        # Verify offers have different values (to ensure they're distinct)
        valores = [oferta.get('valor_ofertado') for oferta in ofertas]
        if len(set(valores)) != 3:
            self.log("❌ Offers should have different valores_ofertados", "ERROR")
            return False
        
        self.log("✅ All 3 offers verified successfully - correctly saved and persisted")
        return True

    def run_multiple_offers_tests(self) -> Dict[str, bool]:
        """Run tests specifically for multiple offers functionality"""
        self.log("🚀 Starting Multiple Offers Functionality Tests")
        self.log(f"Backend URL: {BACKEND_URL}")
        self.log("Testing specific requirements:")
        self.log("  1. Login como admin (gerencia@afinsas / 98564132)")
        self.log("  2. Obtener el primer proceso existente")
        self.log("  3. Agregar 3 ofertas diferentes al proceso usando PUT /api/procesos/{id}")
        self.log("  4. Verificar que las 3 ofertas se guardaron correctamente")
        self.log("  5. Obtener el proceso nuevamente y verificar que tiene 3 ofertas")
        self.log("")
        
        tests = [
            ("Admin Login", self.test_1_admin_login),
            ("Create Test Providers", self.test_30_create_test_providers),
            ("Get First Existing Proceso", self.test_31_get_first_existing_proceso),
            ("Add 3 Different Offers to Proceso", self.test_32_add_multiple_offers_to_proceso),
            ("Verify Offers Were Saved Correctly", self.test_33_verify_offers_persisted)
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
        self.log("🏁 MULTIPLE OFFERS TEST SUMMARY")
        self.log("=" * 50)
        
        for test_name, result in results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            self.log(f"{status} - {test_name}")
        
        self.log(f"\nOverall: {passed}/{total} tests passed")
        
        if passed == total:
            self.log("🎉 All multiple offers tests passed! Functionality is working correctly.")
        else:
            self.log(f"⚠️  {total - passed} test(s) failed. Please check the issues above.")
        
        return results

    def run_all_tests(self) -> Dict[str, bool]:
        """Run all test cases"""
        self.log("🚀 Starting Backend API Tests - Excel Import Functionality Verification")
        self.log(f"Backend URL: {BACKEND_URL}")
        self.log("Testing specific requirements:")
        self.log("  1. Login como admin (gerencia@afinsas / 98564132)")
        self.log("  2. Descargar plantilla de ejemplo para personas-naturales")
        self.log("  3. Descargar plantilla de ejemplo para personas-juridicas")
        self.log("  4. Descargar plantilla de ejemplo para entidades")
        self.log("  5. Verificar que las plantillas son archivos Excel válidos")
        self.log("  6. Importar las plantillas descargadas y verificar que se importan correctamente")
        self.log("")
        
        tests = [
            ("Admin Login", self.test_1_admin_login),
            ("Verify Token", self.test_2_verify_token),
            ("Download Template - Personas Naturales", self.test_24_download_plantilla_personas_naturales),
            ("Download Template - Personas Jurídicas", self.test_25_download_plantilla_personas_juridicas),
            ("Download Template - Entidades", self.test_26_download_plantilla_entidades),
            ("Import Personas Naturales from Excel", self.test_27_import_personas_naturales),
            ("Import Personas Jurídicas from Excel", self.test_28_import_personas_juridicas),
            ("Import Entidades from Excel", self.test_29_import_entidades)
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
            self.log("🎉 All tests passed! Excel import functionality is working correctly.")
        else:
            self.log(f"⚠️  {total - passed} test(s) failed. Please check the issues above.")
        
        return results

def main():
    """Main test runner"""
    tester = BackendTester()
    
    # Check if we should run multiple offers tests specifically
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "multiple-offers":
        results = tester.run_multiple_offers_tests()
    else:
        results = tester.run_all_tests()
    
    # Exit with error code if any tests failed
    if not all(results.values()):
        sys.exit(1)
    
    sys.exit(0)

if __name__ == "__main__":
    main()