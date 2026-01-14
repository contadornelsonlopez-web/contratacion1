"""
Backend API Tests for PDF Generation - Sistema de Contratación Pública
Tests for PDF generation of 24 formatos with content validation
"""
import pytest
import requests
import os

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

# Test credentials
TEST_USERNAME = "gerencia@afinsas"
TEST_PASSWORD = "98564132"

# Test proceso ID - will be dynamically fetched
PROCESO_ID = None
AUTH_TOKEN = None


@pytest.fixture(scope="module")
def auth_token():
    """Get authentication token"""
    global AUTH_TOKEN
    if AUTH_TOKEN:
        return AUTH_TOKEN
    
    response = requests.post(f"{BASE_URL}/api/auth/login", json={
        "username": TEST_USERNAME,
        "password": TEST_PASSWORD
    })
    assert response.status_code == 200, f"Login failed: {response.text}"
    AUTH_TOKEN = response.json().get("token")
    return AUTH_TOKEN


@pytest.fixture(scope="module")
def proceso_id(auth_token):
    """Get a valid proceso ID for testing"""
    global PROCESO_ID
    if PROCESO_ID:
        return PROCESO_ID
    
    response = requests.get(
        f"{BASE_URL}/api/procesos",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 200, f"Failed to get procesos: {response.text}"
    
    procesos = response.json()
    assert len(procesos) > 0, "No procesos found for testing"
    
    PROCESO_ID = procesos[0]["id"]
    return PROCESO_ID


class TestPDFGeneration:
    """Tests for PDF generation endpoints"""
    
    def test_formato_1_pdf_estudios_previos(self, auth_token, proceso_id):
        """Test PDF generation for Formato 1 - Estudios Previos"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/1/pdf",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        # Verify PDF content type
        content_type = response.headers.get('content-type', '')
        assert 'application/pdf' in content_type, f"Expected PDF content type, got {content_type}"
        
        # Verify PDF magic bytes
        assert response.content[:5] == b'%PDF-', "Response should be a valid PDF file"
        
        # Verify content-disposition header
        content_disposition = response.headers.get('content-disposition', '')
        assert 'attachment' in content_disposition, "Should have attachment disposition"
        assert '.pdf' in content_disposition.lower(), "Filename should have .pdf extension"
        assert 'F01' in content_disposition, "Filename should contain format code F01"
        
        # Verify PDF size is reasonable (should be > 10KB for a document with content)
        assert len(response.content) > 10000, f"PDF too small ({len(response.content)} bytes), may be empty"
    
    def test_formato_2_pdf_resolucion_apertura(self, auth_token, proceso_id):
        """Test PDF generation for Formato 2 - Resolución de Apertura"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/2/pdf",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert 'application/pdf' in response.headers.get('content-type', '')
        assert response.content[:5] == b'%PDF-', "Response should be a valid PDF file"
        assert len(response.content) > 5000, "PDF should have reasonable size"
    
    def test_formato_3_pdf_invitacion_publica(self, auth_token, proceso_id):
        """Test PDF generation for Formato 3 - Invitación Pública"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/3/pdf",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert 'application/pdf' in response.headers.get('content-type', '')
        assert response.content[:5] == b'%PDF-', "Response should be a valid PDF file"
    
    def test_formato_5_pdf_acta_evaluador(self, auth_token, proceso_id):
        """Test PDF generation for Formato 5 - Acta Designación del Evaluador"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/5/pdf",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert 'application/pdf' in response.headers.get('content-type', '')
        assert response.content[:5] == b'%PDF-', "Response should be a valid PDF file"
    
    def test_formato_10_pdf_acta_adjudicacion(self, auth_token, proceso_id):
        """Test PDF generation for Formato 10 - Acta de Adjudicación"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/10/pdf",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert 'application/pdf' in response.headers.get('content-type', '')
        assert response.content[:5] == b'%PDF-', "Response should be a valid PDF file"


class TestHTMLContent:
    """Tests for HTML content of formatos"""
    
    def test_formato_1_html_complete_sections(self, auth_token, proceso_id):
        """Test that Formato 1 HTML contains all required sections"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/1/html",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert 'text/html' in response.headers.get('content-type', '')
        
        html_content = response.text.upper()
        
        # Verify all 9 main sections are present
        required_sections = [
            "DEFINICIÓN DE LA NECESIDAD",
            "DESCRIPCIÓN DEL OBJETO",
            "ANÁLISIS QUE SOPORTA",
            "FUNDAMENTOS JURÍDICOS",
            "GARANTÍAS",
            "FUNDAMENTOS QUE SOPORTAN",
            "ANÁLISIS TÉCNICO",
            "REQUISITOS HABILITANTES",
            "EVALUACIÓN DE LAS PROPUESTAS"
        ]
        
        for section in required_sections:
            assert section in html_content, f"Missing section: {section}"
    
    def test_formato_1_html_has_header_footer_css(self, auth_token, proceso_id):
        """Test that Formato 1 HTML has CSS for repeating headers and page numbers"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/1/html",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200
        html_content = response.text
        
        # Check for @page CSS rule
        assert '@page' in html_content, "Missing @page CSS rule"
        
        # Check for running header
        assert 'encabezado-running' in html_content, "Missing running header element"
        
        # Check for page counter in footer
        assert 'counter(page)' in html_content, "Missing page counter"
        assert 'counter(pages)' in html_content, "Missing total pages counter"
        
        # Check for @top-center and @bottom-center
        assert '@top-center' in html_content, "Missing @top-center for header"
        assert '@bottom-center' in html_content, "Missing @bottom-center for footer"
    
    def test_formato_2_html_resolucion_content(self, auth_token, proceso_id):
        """Test that Formato 2 HTML contains resolution content"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/2/html",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200
        html_content = response.text.upper()
        
        # Check for key resolution elements
        assert "RESOLUCIÓN" in html_content or "RESOLUCION" in html_content
        assert "CONSIDERANDO" in html_content
        assert "RESUELVE" in html_content
        assert "ARTÍCULO" in html_content or "ARTICULO" in html_content
    
    def test_formato_3_html_invitacion_content(self, auth_token, proceso_id):
        """Test that Formato 3 HTML contains invitation content"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/3/html",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200
        html_content = response.text.upper()
        
        # Check for key invitation elements
        assert "INVITACIÓN" in html_content or "INVITACION" in html_content
        assert "PRESUPUESTO" in html_content
        assert "PLAZO" in html_content
        assert "CRITERIOS" in html_content
    
    def test_formato_5_html_evaluador_content(self, auth_token, proceso_id):
        """Test that Formato 5 HTML contains evaluator designation content"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/5/html",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200
        html_content = response.text.upper()
        
        # Check for key evaluator designation elements
        assert "EVALUADOR" in html_content
        assert "DESIGNACIÓN" in html_content or "DESIGNACION" in html_content
        assert "CONSEJO DIRECTIVO" in html_content
    
    def test_formato_10_html_evaluacion_resultados_content(self, auth_token, proceso_id):
        """Test that Formato 10 HTML contains evaluation results content"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/10/html",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200
        html_content = response.text.upper()
        
        # Check for key evaluation results elements (Formato 10 is "Evaluación y Publicación Resultados")
        assert "EVALUACIÓN" in html_content or "EVALUACION" in html_content
        assert "RESULTADOS" in html_content or "PROPONENTE" in html_content


class TestAllFormatosPDF:
    """Test PDF generation for all 24 formatos"""
    
    @pytest.mark.parametrize("formato_id", range(1, 25))
    def test_all_formatos_pdf_generation(self, auth_token, proceso_id, formato_id):
        """Test that all 24 formatos generate valid PDFs"""
        response = requests.get(
            f"{BASE_URL}/api/procesos/{proceso_id}/formato/{formato_id}/pdf",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        # All formatos should return 200 and valid PDF
        assert response.status_code == 200, f"Formato {formato_id} failed with status {response.status_code}"
        assert 'application/pdf' in response.headers.get('content-type', ''), f"Formato {formato_id} not returning PDF"
        assert response.content[:5] == b'%PDF-', f"Formato {formato_id} not a valid PDF"
        
        # Verify minimum size (at least 3KB for any document)
        assert len(response.content) > 3000, f"Formato {formato_id} PDF too small ({len(response.content)} bytes)"


class TestFormatosLista:
    """Tests for formatos list endpoint"""
    
    def test_get_24_formatos(self, auth_token):
        """Test that exactly 24 formatos are returned"""
        response = requests.get(
            f"{BASE_URL}/api/formatos",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        assert response.status_code == 200
        formatos = response.json()
        
        assert len(formatos) == 24, f"Expected 24 formatos, got {len(formatos)}"
        
        # Verify format structure
        for formato in formatos:
            assert "id" in formato
            assert "nombre" in formato
            assert "codigo" in formato
        
        # Verify IDs are 1-24
        ids = [f["id"] for f in formatos]
        assert sorted(ids) == list(range(1, 25)), "Formato IDs should be 1-24"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
