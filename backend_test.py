import requests
import sys
import json
from datetime import datetime

class AptitudeMasterAPITester:
    def __init__(self, base_url="https://brain-boost-92.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.session = requests.Session()
        self.session.headers.update({'Content-Type': 'application/json'})
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name, success, details=""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name} - PASSED")
        else:
            print(f"❌ {name} - FAILED: {details}")
        
        self.test_results.append({
            "test": name,
            "success": success,
            "details": details,
            "timestamp": datetime.now().isoformat()
        })

    def test_public_endpoints(self):
        """Test endpoints that don't require authentication"""
        print("\n🔍 Testing Public Endpoints...")
        
        # Test GET /api/topics
        try:
            response = self.session.get(f"{self.api_url}/topics")
            if response.status_code == 200:
                topics = response.json()
                if isinstance(topics, list) and len(topics) == 24:
                    self.log_test("GET /api/topics", True, f"Retrieved {len(topics)} topics")
                    
                    # Verify topic structure
                    if topics and all(key in topics[0] for key in ['id', 'name', 'description', 'lessons_count', 'challenges_count']):
                        self.log_test("Topics structure validation", True)
                    else:
                        self.log_test("Topics structure validation", False, "Missing required fields")
                else:
                    self.log_test("GET /api/topics", False, f"Expected 24 topics, got {len(topics) if isinstance(topics, list) else 'non-list'}")
            else:
                self.log_test("GET /api/topics", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("GET /api/topics", False, str(e))

        # Test GET /api/topics/{topic_id}/lessons for topics with lessons
        test_topics = ["number-systems", "percentage"]
        for topic_id in test_topics:
            try:
                response = self.session.get(f"{self.api_url}/topics/{topic_id}/lessons")
                if response.status_code == 200:
                    lessons = response.json()
                    if isinstance(lessons, list) and len(lessons) > 0:
                        self.log_test(f"GET /api/topics/{topic_id}/lessons", True, f"Retrieved {len(lessons)} lessons")
                        
                        # Verify lesson structure
                        if lessons and all(key in lessons[0] for key in ['id', 'topic_id', 'title', 'content', 'examples', 'tips']):
                            self.log_test(f"Lessons structure validation for {topic_id}", True)
                        else:
                            self.log_test(f"Lessons structure validation for {topic_id}", False, "Missing required fields")
                    else:
                        self.log_test(f"GET /api/topics/{topic_id}/lessons", True, "No lessons found (expected for some topics)")
                else:
                    self.log_test(f"GET /api/topics/{topic_id}/lessons", False, f"Status: {response.status_code}")
            except Exception as e:
                self.log_test(f"GET /api/topics/{topic_id}/lessons", False, str(e))

        # Test GET /api/topics/{topic_id}/challenges
        for topic_id in test_topics:
            try:
                response = self.session.get(f"{self.api_url}/topics/{topic_id}/challenges")
                if response.status_code == 200:
                    challenges = response.json()
                    if isinstance(challenges, list):
                        self.log_test(f"GET /api/topics/{topic_id}/challenges", True, f"Retrieved {len(challenges)} challenges")
                        
                        # Verify challenge structure if challenges exist
                        if challenges and all(key in challenges[0] for key in ['id', 'topic_id', 'question', 'options', 'correct_answer', 'explanation']):
                            self.log_test(f"Challenges structure validation for {topic_id}", True)
                        elif len(challenges) == 0:
                            self.log_test(f"Challenges structure validation for {topic_id}", True, "No challenges found")
                        else:
                            self.log_test(f"Challenges structure validation for {topic_id}", False, "Missing required fields")
                    else:
                        self.log_test(f"GET /api/topics/{topic_id}/challenges", False, "Response is not a list")
                else:
                    self.log_test(f"GET /api/topics/{topic_id}/challenges", False, f"Status: {response.status_code}")
            except Exception as e:
                self.log_test(f"GET /api/topics/{topic_id}/challenges", False, str(e))

    def test_auth_endpoints_without_session(self):
        """Test authentication endpoints without valid session"""
        print("\n🔍 Testing Auth Endpoints (Unauthenticated)...")
        
        # Test GET /api/auth/me without session
        try:
            response = self.session.get(f"{self.api_url}/auth/me")
            if response.status_code == 401:
                self.log_test("GET /api/auth/me (unauthenticated)", True, "Correctly returns 401")
            else:
                self.log_test("GET /api/auth/me (unauthenticated)", False, f"Expected 401, got {response.status_code}")
        except Exception as e:
            self.log_test("GET /api/auth/me (unauthenticated)", False, str(e))

        # Test GET /api/progress without session
        try:
            response = self.session.get(f"{self.api_url}/progress")
            if response.status_code == 401:
                self.log_test("GET /api/progress (unauthenticated)", True, "Correctly returns 401")
            else:
                self.log_test("GET /api/progress (unauthenticated)", False, f"Expected 401, got {response.status_code}")
        except Exception as e:
            self.log_test("GET /api/progress (unauthenticated)", False, str(e))

        # Test POST /api/progress/update without session
        try:
            response = self.session.post(f"{self.api_url}/progress/update", 
                                       json={"topic_id": "number-systems", "lesson_id": "test"})
            if response.status_code == 401:
                self.log_test("POST /api/progress/update (unauthenticated)", True, "Correctly returns 401")
            else:
                self.log_test("POST /api/progress/update (unauthenticated)", False, f"Expected 401, got {response.status_code}")
        except Exception as e:
            self.log_test("POST /api/progress/update (unauthenticated)", False, str(e))

        # Test POST /api/quiz/submit without session
        try:
            response = self.session.post(f"{self.api_url}/quiz/submit", 
                                       json={"challenge_id": "test", "selected_answer": 0, "time_taken": 30})
            if response.status_code == 401:
                self.log_test("POST /api/quiz/submit (unauthenticated)", True, "Correctly returns 401")
            else:
                self.log_test("POST /api/quiz/submit (unauthenticated)", False, f"Expected 401, got {response.status_code}")
        except Exception as e:
            self.log_test("POST /api/quiz/submit (unauthenticated)", False, str(e))

    def test_invalid_endpoints(self):
        """Test invalid endpoints and edge cases"""
        print("\n🔍 Testing Invalid Endpoints...")
        
        # Test non-existent topic
        try:
            response = self.session.get(f"{self.api_url}/topics/non-existent-topic/lessons")
            if response.status_code in [200, 404]:  # Both are acceptable
                lessons = response.json() if response.status_code == 200 else []
                if isinstance(lessons, list) and len(lessons) == 0:
                    self.log_test("GET lessons for non-existent topic", True, "Returns empty list")
                else:
                    self.log_test("GET lessons for non-existent topic", False, f"Unexpected response: {lessons}")
            else:
                self.log_test("GET lessons for non-existent topic", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("GET lessons for non-existent topic", False, str(e))

        # Test non-existent endpoint
        try:
            response = self.session.get(f"{self.api_url}/non-existent-endpoint")
            if response.status_code == 404:
                self.log_test("GET non-existent endpoint", True, "Correctly returns 404")
            else:
                self.log_test("GET non-existent endpoint", False, f"Expected 404, got {response.status_code}")
        except Exception as e:
            self.log_test("GET non-existent endpoint", False, str(e))

    def test_cors_and_headers(self):
        """Test CORS and header configurations"""
        print("\n🔍 Testing CORS and Headers...")
        
        try:
            response = self.session.options(f"{self.api_url}/topics")
            # Check if CORS headers are present
            cors_headers = ['Access-Control-Allow-Origin', 'Access-Control-Allow-Methods', 'Access-Control-Allow-Headers']
            cors_present = any(header in response.headers for header in cors_headers)
            
            if cors_present or response.status_code in [200, 405]:  # 405 is also acceptable for OPTIONS
                self.log_test("CORS configuration", True, "CORS headers present or OPTIONS handled")
            else:
                self.log_test("CORS configuration", False, f"No CORS headers found, status: {response.status_code}")
        except Exception as e:
            self.log_test("CORS configuration", False, str(e))

    def run_all_tests(self):
        """Run all backend tests"""
        print("🚀 Starting AptitudeMaster Backend API Tests")
        print(f"Testing against: {self.base_url}")
        print("=" * 60)
        
        self.test_public_endpoints()
        self.test_auth_endpoints_without_session()
        self.test_invalid_endpoints()
        self.test_cors_and_headers()
        
        print("\n" + "=" * 60)
        print(f"📊 Test Results: {self.tests_passed}/{self.tests_run} tests passed")
        
        if self.tests_passed == self.tests_run:
            print("🎉 All tests passed!")
            return 0
        else:
            print(f"⚠️  {self.tests_run - self.tests_passed} tests failed")
            return 1

    def get_test_summary(self):
        """Get detailed test summary"""
        return {
            "total_tests": self.tests_run,
            "passed_tests": self.tests_passed,
            "failed_tests": self.tests_run - self.tests_passed,
            "success_rate": round((self.tests_passed / self.tests_run) * 100, 2) if self.tests_run > 0 else 0,
            "test_details": self.test_results
        }

def main():
    tester = AptitudeMasterAPITester()
    exit_code = tester.run_all_tests()
    
    # Save detailed results
    summary = tester.get_test_summary()
    with open('/app/backend_test_results.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    print(f"\n📄 Detailed results saved to: /app/backend_test_results.json")
    return exit_code

if __name__ == "__main__":
    sys.exit(main())