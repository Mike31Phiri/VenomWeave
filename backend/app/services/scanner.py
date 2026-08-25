from sqlalchemy.orm import Session
from datetime import datetime
from app.models.scan import Scan
from app.models.pipeline import Pipeline
from app.models.finding import Finding
from app.services.pipeline_analyzer import PipelineAnalyzer
from app.services.dependency_analyzer import DependencyAnalyzer
from app.services.risk_engine import RiskEngine

class ScannerService:
    def __init__(self, db: Session):
        self.db = db
        self.pipeline_analyzer = PipelineAnalyzer()
        self.dependency_analyzer = DependencyAnalyzer()
        self.risk_engine = RiskEngine()

    def run_scan(self, scan_id: int):
        scan = self.db.query(Scan).filter(Scan.id == scan_id).first()
        if not scan:
            return
            
        scan.status = "RUNNING"
        self.db.commit()

        try:
            pipelines = self.db.query(Pipeline).filter(Pipeline.repository_id == scan.repository_id).all()
            
            all_findings = []
            
            for pipeline in pipelines:
                # Analyze pipeline content
                findings_data = self.pipeline_analyzer.analyze(pipeline.content)
                for fd in findings_data:
                    fd["file"] = pipeline.file_path
                    fd["scan_id"] = scan.id
                    finding = Finding(**fd)
                    all_findings.append(finding)
                    self.db.add(finding)
                
                # Analyze dependencies if applicable
                dep_findings_data = self.dependency_analyzer.analyze(pipeline.file_path, pipeline.content)
                for fd in dep_findings_data:
                    fd["file"] = pipeline.file_path
                    fd["scan_id"] = scan.id
                    finding = Finding(**fd)
                    all_findings.append(finding)
                    self.db.add(finding)

            self.db.commit()

            # Calculate Risk
            scan.risk_score = self.risk_engine.calculate_score(all_findings)
            scan.risk_level = self.risk_engine.determine_level(scan.risk_score)
            
            scan.status = "COMPLETED"
            scan.completed_at = datetime.utcnow()
            self.db.commit()

        except Exception as e:
            scan.status = "FAILED"
            scan.completed_at = datetime.utcnow()
            self.db.commit()
            print(f"Scan failed: {e}")
