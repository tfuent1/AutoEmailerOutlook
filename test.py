from emailer import Emailer
import pytest

class TestEmailer:
    def test_string_builder_format(self):
        assert Emailer.stringBuilder("testProperEmail.json") == "Erin.Bryson@la.gov; Sandra.Bernard@la.gov; Shilpa.Yadlapalli@la.gov; TaShyra.Harris@la.gov; DOA-OTS-APPDM-LAMEDS-REPORTING-TEAM@la.gov; "

    def test_subject_and_body_propagation(self):
        testEmail = Emailer("Test Email Subject", "Test Email Body", "c:\\Users\\P00355102\\Documents\\Test\\TEST EE-168916_2023_12_18.xlsx", "testProperEmail.json")
        assert testEmail.subject == "Test Email Subject"
        assert testEmail.body == "Test Email Body"
        assert testEmail.attachmentPath == "c:\\Users\\P00355102\\Documents\\Test\\TEST EE-168916_2023_12_18.xlsx"

    def test_fail_email_format_validation_raises_value_error(self):
        with pytest.raises(ValueError):
            Emailer("Test Email Subject", "Test Email Body", "c:\\Users\\P00355102\\Documents\\Test\\TEST EE-168916_2023_12_18.xlsx", "testImproperEmail.json")           
            Emailer("Test Email Subject", "Test Email Body", "c:\\Users\\P00355102\\Documents\\Test\\TEST EE-168916_2023_12_18.xlsx", "testNonLaGovEmail.json")
            
    def test_fail_null_file_raises_type_error(self):
        with pytest.raises(TypeError):
            Emailer("Test Email Subject", "Test Email Body", "c:\\Users\\P00355102\\Documents\\Test\\TEST EE-168916_2023_12_18.xlsx", None)

    def test_fail_non_existent_file_raises_file_not_found_error(self):
        with pytest.raises(FileNotFoundError):
            Emailer("Test Email Subject", "Test Email Body", "c:\\Users\\P00355102\\Documents\\Test\\TEST EE-168916_2023_12_18.xlsx", "")
            Emailer("Test Email Subject", "Test Email Body", "c:\\Users\\P00355102\\Documents\\Test\\TEST EE-168916_2023_12_18.xlsx", "randomstring")

    def test_file_attachment_path_not_valid_raises_file_not_found_error(self):
        with pytest.raises(FileNotFoundError):
            Emailer("Test Email Subject", "Test Email Body", 5, "testProperEmail.json")

    def test_none_attachment_value_creates_email_without_attachment(self):
        testEmail = Emailer("Test Email Subject", "Test Email Body", None, "testProperEmail.json")
        assert testEmail.subject == "Test Email Subject"
        assert testEmail.body == "Test Email Body"
        assert testEmail.attachmentPath == None
        assert testEmail.jsonFile == "testProperEmail.json"

