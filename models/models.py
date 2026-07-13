from enum import Enum
from pydantic import BaseModel, Field
from datetime import datetime
class AgentType(str, Enum):
    """Enum for agent types."""
    LAPTOP_AGENT = "laptop_agent"
    GPU_AGENT = "gpu_agent"
    NETWORK_AGENT = "network_agent"
    DISK_AGENT = "disk_agent"
    WINDOWS_AGENT = "windows_agent"
    KNOWLEDGE_AGENT = "knowledge_agent"
    MODERATOR_AGENT = "moderator_agent"
    RESPONSE_AGENT = "response_agent"

class WorkFlowType(str, Enum):
    """Enum for workflow types."""
    SEQUENTIAL_WORKFLOW = "sequential_workflow"
    CONCURRENT_WORKFLOW = "concurrent_workflow"
    HANDOFF_WORKFLOW = "handoff_workflow"
    CHAT_GROUP_WORKFLOW = "chat_group_workflow"
    MAGNETIC_WORKFLOW = "magnetic_workflow"

class IntentType(str, Enum):
    """Enum for intent types."""
    DIAGNOSTIC = "diagnostic"
    KNOWLEDGE = "knowledge"
    RECOMMENDATION = "recommendation"
    INFORMATION = "information"
    ACTION = "action"

class TaskType(str, Enum):
    """Enum for task types."""
    DIAGNOSTIC_TASK = "diagnostic_task"
    KNOWLEDGE_TASK = "knowledge_task"
    RECOMMENDATION_TASK = "recommendation_task"
    INFORMATION_TASK = "information_task"
    ACTION_TASK = "action_task"

class Priority(str, Enum):
    """Enum for task priority levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Status(str, Enum):
    """Enum for task status."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

class Severity(str, Enum):
    """Enum for task severity levels."""
    HEALTHY = "healthy"
    WARNING = "warning"
    CRITICAL = "critical"
    INFO = "info"

class OperatingSystem(str, Enum):
    """Enum for operating systems."""
    WINDOWS = "windows"
    LINUX = "linux"
    MACOS = "macos"

class Components(str,Enum):
    CPU = "cpu"
    RAM = "ram"
    DISK = "disk"
    GPU = "gpu"
    NETWORK = "network"

class BaseRequest(BaseModel):
    request_id : int = Field(..., description="Request id ")
    timestamp: datetime = Field(..., description="Time when requested")
    user_query: str = Field(..., description="Querry given by user")

class BaseResponse(BaseModel):
    request_id : int  = Field(..., description="Response id")
    status : Status = Field(..., description="Status of the current process")
    executionTime : str = Field(..., description="How much time it executed")

class ErrorModel(BaseModel):
    errorCode: int = Field(..., description="error code")
    errorMessage: str = Field(..., description="Error Message")
    exception: str = Field(...,description="exception that got during execution")
    suggestion: str = Field(..., description="suggestion that is given by llm")

class MetaData(BaseModel):
    timestamp: datetime = Field(..., description="How much time process got executed")
    workflowUsed:WorkFlowType  = Field(..., description="which workflow is used")
    agentName: AgentType = Field(..., description="which agent is used")
    modelUsed: str = Field(..., description="which model is used")

class Task(BaseModel):
    taskId : int = Field(..., description="Unique identifier")
    taskType : TaskType = Field(..., description="What work needs to be done")
    name:str = Field(...,description="Name of the task")
    description: str = Field(..., description="description about the task")
    assignedAgent: AgentType = Field(..., description="Which agent should execure it")
    priority : Priority = Field(..., description="which priority level it should be")
    status: Status = Field(..., description="Status of the task")
    dependencies_task_id : list[str] = Field(default_factory=list, description="Optional list of tasks that must finsh first")


class Recommendation(BaseModel):
    title : str = Field(..., description="Short Recommendation")
    description : str = Field(..., description="Deatailed Recomendation")
    priority : Priority = Field(..., description="How important this recommendation is")
    reason : str = Field(..., description="Why this recommendation was generated")
    expexted_impact : str = Field(..., description="what imporovement the user can expect")

class DiagnosticIssue(BaseModel):
    component : Components = Field(...,description="Which part of system is that the issue is diagnose")
    title : str = Field(...,description="Issue Name")
    description : str = Field(..., description="What is happening")
    severity : Severity = Field(..., description="Warning or critical")
    currentValue : int | str  = Field(..., description="Current Messurement")
    threshold : int = Field(..., description="Expected Limit")
    recommendation : Recommendation = Field(..., description="Recomendation object")

class ToolResult(BaseModel):
    toolName : str = Field(..., description="Which tool produced the result")
    sucess : bool = Field(..., description="Whether it succeeded")
    rawData : dict = Field(..., description="Raw output from the tool")
    executionTime : datetime = Field(..., description="how long it took")
    error : ErrorModel = Field(..., description="Error Information")

class WorkflowContext(BaseModel):
    workflowId : int = Field(..., description="Current Workflow")
    workflowType : WorkFlowType = Field(..., description="Which workflow is running")
    currentStep : str = Field(..., description="which step is executing")
    completedTasks : Task = Field(..., description="Finshed tasks")
    pendingTasks : Task = Field(...,description="Remaining Task")
    taskResults : str = Field(..., description="Results collectted so far")
    sharedData : str = Field(..., description="Information Shared acrros agents")
    executionHistory : str = Field(..., description="what has happened so far")

class HealthStatus(BaseModel):
    overall_status : Severity = Field(..., description="Status of the health")
    healt_score : int = Field(..., description="score of the components")
    issue_count : int = Field(..., description="Number of Issues")
    warning_count : int = Field(..., description="number of warnings")
    critical_count : int = Field(..., description="Number of critical issues")

class DiagnosticSummary(BaseModel):
    health_status : HealthStatus = Field(..., description="Hwalth satus")
    diagnostic_issues : list[DiagnosticIssue] = Field(..., description="List of all diagnostic Issues")
    recommendations : list[Recommendation] = Field(..., description="List of all recommendations")
    overall_summary : str = Field(..., description="Overall summary of diagnosis")
    overall_score : int = Field(..., description="overall score of diagnosis")