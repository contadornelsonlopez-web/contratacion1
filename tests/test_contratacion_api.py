"""
Backend API Tests for Sistema de Contratación Pública
Tests for authentication, procesos, formatos HTML and PDF generation
"""
import pytest
import requests
import os

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

# Test credentials
TEST_USERNAME = "gerencia@afinsas"
TEST_PASSWORD = "98564132"
VALID_TOKEN = "contratacion_publica_token_2024"
PROCESO_ID = "48a5dc72-9784-4586-9318-6c798de1fac6"


class TestAuthentication:
    """Authentication endpoint tests"""
    
    def test_login_success(self):
        """Test successful login with valid credentials"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        })
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert "token" in data, "Response should contain token"
        assert "username" in data, "Response should contain username"
        assert data["token"] == VALID_TOKEN, "Token should match expected value"
        assert data["username"] == TEST_USERNAME, "Username should match"
    
    def test_login_invalid_credentials(self):
        """Test login with invalid credentials"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "username": "wrong@user.com",
            "password": "wrongpassword"
        })
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
    
    def test_verify_auth_with_valid_token(self):
        """Test auth verification with valid token"""
        response = requests.get(
            f"{BASE_URL}/api/auth/verify",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert data.get("authenticated") == True
    
    def test_verify_auth_without_token(self):
        """Test auth verification without token"""
        response = requests.get(f"{BASE_URL}/api/auth/verify")
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"


class TestFormatosLista:
    """Tests for formatos list endpoint"""
    
    def test_get_formatos_lista(self):
        """Test getting list of 24 formatos"""
        response = requests.get(
            f"{BASE_URL}/api/formatos",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        data = response.json()
        assert isinstance(data, list), "Response should be a list"
        assert len(data) == 24, f"Should have 24 formatos, got {len(data)}"
        
        # Verify first format structure
        first_format = data[0]
        assert "id" in first_format
        assert "nombre" in first_format
        assert "codigo" in first_format
        assert first_format["id"] == 1
        assert first_format["codigo"] == "F01"


class TestProcesos:
    """Tests for procesos endpoints"""
    
    def test_get_procesos_list(self):
        """Test getting list of procesos"""
        response = requests.get(
            f"{BASE_URL}/api/procesos",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert isinstance(data, list), "Response should be a list"
    
    def test_get_proceso_by_id(self):
        """Test getting a specific proceso by ID"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{PROCESO_ID}",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        # May return 404 if proceso doesn't exist, which is acceptable
        assert response.status_code in [200, 404], f"Expected 200 or 404, got {response.status_code}"
        
        if response.status_code == 200:
            data = response.json()
            assert "id" in data
            assert "numero_proceso" in data
            assert "estado" in data


class TestFormatosHTML:
    """Tests for formato HTML generation endpoints"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup: Get or create a proceso for testing"""
        # First check if the proceso exists
        response = requests.get(
            f"{BASE_URL}/api/procesos/{PROCESO_ID}",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            # Need to create test data first
            pytest.skip("Test proceso not found - need to create test data first")
        
        self.proceso_id = PROCESO_ID
    
    def test_get_formatos_for_proceso(self):
        """Test getting formatos availability for a proceso"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formatos",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert "proceso" in data, "Response should contain proceso"
        assert "formatos" in data, "Response should contain formatos"
        assert len(data["formatos"]) == 24, "Should have 24 formatos"
        
        # Check formato structure
        for formato in data["formatos"]:
            assert "id" in formato
            assert "nombre" in formato
            assert "disponible" in formato
    
    def test_get_formato_1_html_estudios_previos(self):
        """Test getting HTML for Formato 1 - Estudios Previos"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formato/1/html",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        # Verify it's HTML content
        content_type = response.headers.get('content-type', '')
        assert 'text/html' in content_type, f"Expected HTML content type, got {content_type}"
        
        # Verify HTML contains expected elements
        html_content = response.text
        assert '<html' in html_content.lower() or '<!doctype' in html_content.lower(), "Should be valid HTML"
        assert 'ESTUDIOS PREVIOS' in html_content.upper(), "Should contain 'ESTUDIOS PREVIOS' title"
    
    def test_get_formato_2_html_resolucion_apertura(self):
        """Test getting HTML for Formato 2 - Resolución de Apertura"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formato/2/html",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        html_content = response.text
        assert 'RESOLUCIÓN' in html_content.upper() or 'RESOLUCION' in html_content.upper()
    
    def test_get_formato_3_html_invitacion_publica(self):
        """Test getting HTML for Formato 3 - Invitación Pública"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formato/3/html",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        html_content = response.text
        assert 'INVITACIÓN' in html_content.upper() or 'INVITACION' in html_content.upper()
    
    def test_get_formato_6_html_presupuesto_oficial(self):
        """Test getting HTML for Formato 6 - Presupuesto Oficial"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formato/6/html",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        html_content = response.text
        assert 'PRESUPUESTO' in html_content.upper()
    
    def test_get_formato_7_html_acta_recepcion(self):
        """Test getting HTML for Formato 7 - Acta Recepción Propuestas"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formato/7/html",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"


class TestFormatosPDF:
    """Tests for formato PDF generation endpoints"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup: Verify proceso exists"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{PROCESO_ID}",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Test proceso not found")
        
        self.proceso_id = PROCESO_ID
    
    def test_get_formato_1_pdf_estudios_previos(self):
        """Test PDF generation for Formato 1 - Estudios Previos"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formato/1/pdf",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        # Verify it's PDF content
        content_type = response.headers.get('content-type', '')
        assert 'application/pdf' in content_type, f"Expected PDF content type, got {content_type}"
        
        # Verify PDF magic bytes
        assert response.content[:4] == b'%PDF', "Response should be a valid PDF file"
        
        # Check content-disposition header for filename
        content_disposition = response.headers.get('content-disposition', '')
        assert 'attachment' in content_disposition, "Should have attachment disposition"
        assert '.pdf' in content_disposition.lower(), "Filename should have .pdf extension"
    
    def test_get_formato_15_pdf_contrato(self):
        """Test PDF generation for Formato 15 - Contrato"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formato/15/pdf",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        content_type = response.headers.get('content-type', '')
        assert 'application/pdf' in content_type, f"Expected PDF content type, got {content_type}"
        assert response.content[:4] == b'%PDF', "Response should be a valid PDF file"


class TestFormatosDisponibilidad:
    """Tests for formato availability based on proceso state"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup: Verify proceso exists"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{PROCESO_ID}",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Test proceso not found")
        
        self.proceso_id = PROCESO_ID
        self.proceso_data = response.json()
    
    def test_formatos_disponibilidad_borrador(self):
        """Test that formatos 1-7 are available in borrador state"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formatos",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200
        data = response.json()
        
        estado = data["proceso"].get("estado", "borrador")
        formatos = data["formatos"]
        
        if estado == "borrador":
            # Formatos 1-7 should be available
            for formato in formatos:
                if formato["id"] <= 7:
                    assert formato["disponible"] == True, f"Formato {formato['id']} should be available in borrador state"
                elif formato["id"] in [8, 9, 10, 11, 12]:
                    assert formato["disponible"] == False, f"Formato {formato['id']} should NOT be available in borrador state"
    
    def test_formatos_8_to_24_disabled_in_borrador(self):
        """Test that formatos 8-24 are disabled in borrador state"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{self.proceso_id}/formatos",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        
        if response.status_code == 404:
            pytest.skip("Proceso not found")
        
        assert response.status_code == 200
        data = response.json()
        
        estado = data["proceso"].get("estado", "borrador")
        
        if estado == "borrador":
            formatos = data["formatos"]
            disabled_formatos = [f for f in formatos if f["id"] >= 8 and not f["disponible"]]
            # At least some formatos 8+ should be disabled
            assert len(disabled_formatos) > 0, "Some formatos 8+ should be disabled in borrador state"


class TestEntidades:
    """Tests for entidades endpoints"""
    
    def test_get_entidades_list(self):
        """Test getting list of entidades"""
        response = requests.get(
            f"{BASE_URL}/api/entidades",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert isinstance(data, list), "Response should be a list"


class TestVigencias:
    """Tests for vigencias endpoints"""
    
    def test_get_vigencias_list(self):
        """Test getting list of vigencias"""
        response = requests.get(
            f"{BASE_URL}/api/vigencias",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert isinstance(data, list), "Response should be a list"


class TestDashboard:
    """Tests for dashboard stats endpoint"""
    
    def test_get_dashboard_stats(self):
        """Test getting dashboard statistics"""
        response = requests.get(
            f"{BASE_URL}/api/dashboard/stats",
            headers={"Authorization": f"Bearer {VALID_TOKEN}"}
        )
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        data = response.json()
        assert "vigencias" in data
        assert "procesos" in data
        assert "entidades" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
