from __future__ import annotations

import os
import subprocess
import textwrap
from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf"
OUT.mkdir(parents=True, exist_ok=True)
PDF = OUT / "kubernetes-minikube-evidence.pdf"
NS = "student-services"


def cmd(command: str, timeout: int = 180) -> str:
    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", command],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
    )
    return f"PS> {command}\n\n{result.stdout.strip()}\n\n[exit code: {result.returncode}]"


def terminal(text: str) -> str:
    return text.replace("\r", "")


def add_capture(story, title: str, caption: str, output: str):
    story.append(Paragraph(title, styles["Section"]))
    story.append(Paragraph(caption, styles["Caption"]))
    story.append(Spacer(1, 3 * mm))
    lines = terminal(output).splitlines()
    max_lines = 42
    for start in range(0, len(lines), max_lines):
        chunk = "\n".join(lines[start : start + max_lines])
        data = [[Paragraph(chunk.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>"), styles["Terminal"])]]
        box = Table(data, colWidths=[260 * mm])
        box.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#111827")),
            ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#d1fae5")),
            ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#374151")),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(box)
        if start + max_lines < len(lines):
            story.append(Spacer(1, 3 * mm))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#6b7280"))
    canvas.drawString(15 * mm, 9 * mm, "Student Services Platform - Kubernetes / Minikube Evidence")
    canvas.drawRightString(282 * mm, 9 * mm, f"Page {doc.page}")
    canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCustom", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=24, leading=29, textColor=colors.HexColor("#12355b"), spaceAfter=6 * mm))
styles.add(ParagraphStyle(name="Subtitle", parent=styles["Normal"], fontSize=11, leading=16, textColor=colors.HexColor("#374151"), spaceAfter=5 * mm))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=colors.HexColor("#12355b"), spaceBefore=4 * mm, spaceAfter=2 * mm))
styles.add(ParagraphStyle(name="Caption", parent=styles["Normal"], fontSize=9, leading=12, textColor=colors.HexColor("#4b5563"), spaceAfter=2 * mm))
styles.add(ParagraphStyle(name="Terminal", fontName="Courier", fontSize=7.1, leading=9.1, textColor=colors.HexColor("#d1fae5")))
styles.add(ParagraphStyle(name="Small", parent=styles["Normal"], fontSize=9, leading=12, textColor=colors.HexColor("#374151")))


def main():
    evidence = []
    evidence.append(("Cluster readiness", "Confirms Minikube is active and the Kubernetes node is Ready.", cmd("minikube status; kubectl config current-context; kubectl get nodes")))
    evidence.append(("Deployments, Services, ConfigMaps and Secret", "Resource inventory in the isolated student-services namespace. Secret values are intentionally not printed.", cmd("kubectl get deployments,services,configmaps,secrets -n student-services")))
    evidence.append(("All workloads healthy", "Every database, backend service, and frontend pod is Ready.", cmd("kubectl get pods -n student-services")))
    evidence.append(("Readiness and liveness probes", "Deployment description shows the HTTP probes configured on the user service: /health for liveness and /ready for readiness.", cmd("kubectl describe deployment user-service -n student-services | Select-String -Pattern 'Liveness|Readiness|/health|/ready|Replicas|Image:'")))

    evidence.append(("Scaling to three replicas", "The accommodation service is scaled from one replica to three and its endpoints are shown.", cmd("kubectl scale deployment accommodation-service --replicas=3 -n student-services; kubectl rollout status deployment/accommodation-service -n student-services; kubectl get pods -l app=accommodation-service -n student-services; kubectl get endpoints accommodation-service -n student-services")))

    evidence.append(("Rolling update", "A visible environment version change triggers a real Deployment RollingUpdate while preserving availability.", cmd("kubectl set env deployment/user-service SSP_DEMO_VERSION=v2 -n student-services; kubectl rollout status deployment/user-service -n student-services; kubectl rollout history deployment/user-service -n student-services")))

    evidence.append(("Rollback", "The previous user-service revision is restored and the rollout completes successfully.", cmd("kubectl rollout undo deployment/user-service -n student-services; kubectl rollout status deployment/user-service -n student-services; kubectl rollout history deployment/user-service -n student-services")))

    # Return the demonstration workload to its original replica count while capturing the final state.
    evidence.append(("Final state after rollback", "The scaled demonstration workload is returned to one replica; all workloads remain healthy. The full pod inventory is captured earlier in this report.", cmd("kubectl scale deployment accommodation-service --replicas=1 -n student-services; kubectl rollout status deployment/accommodation-service -n student-services; kubectl get deployments -n student-services; kubectl get pods -n student-services --no-headers | Select-String 'Running' | Measure-Object")))

    doc = SimpleDocTemplate(str(PDF), pagesize=landscape(A4), leftMargin=15 * mm, rightMargin=15 * mm, topMargin=13 * mm, bottomMargin=15 * mm, title="Kubernetes Minikube Evidence")
    story = []
    story.append(Paragraph("Kubernetes (Minikube) Evidence Report", styles["TitleCustom"]))
    story.append(Paragraph("Student Services Platform | Live command output collected from the student-services namespace", styles["Subtitle"]))
    story.append(Paragraph(f"Evidence captured: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Cluster: minikube | Namespace: {NS}", styles["Small"]))
    story.append(Spacer(1, 8 * mm))
    summary = [
        [Paragraph("Requirement", styles["Small"]), Paragraph("Evidence included", styles["Small"])],
        [Paragraph("Kubernetes platform", styles["Small"]), Paragraph("Minikube status, Ready node, Deployments, Services, ConfigMaps, Secret, and healthy pods", styles["Small"])],
        [Paragraph("Probes", styles["Small"]), Paragraph("Deployment description showing /health liveness and /ready readiness probes", styles["Small"])],
        [Paragraph("Scaling", styles["Small"]), Paragraph("Accommodation service scaled to 3 replicas with service endpoints", styles["Small"])],
        [Paragraph("Rolling update", styles["Small"]), Paragraph("Live v2 environment change with rollout status and revision history", styles["Small"])],
        [Paragraph("Rollback", styles["Small"]), Paragraph("Previous revision restored with rollout status and history", styles["Small"])],
    ]
    table = Table(summary, colWidths=[48 * mm, 205 * mm])
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dbeafe")), ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9ca3af")), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("PADDING", (0, 0), (-1, -1), 6)]))
    story.append(table)
    story.append(PageBreak())
    for index, (title, caption, output) in enumerate(evidence):
        add_capture(story, title, caption, output)
        if index != len(evidence) - 1:
            story.append(PageBreak())
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(PDF)


if __name__ == "__main__":
    main()
