import dataclasses

#업데이트 체커 상태 VO
@dataclasses.dataclass
class UpdateCheckerStatusVO:

    #어플 이름
    app_name: str = "UpdateChecker"
    
    #실행중 여부
    is_running: bool = False

    #업데이트 가능 여부
    is_update_available: bool = False

    #진행도
    progress: float = 0.0

    # 객체 첫 생성 시 실행되는 메서드 작성
    def __post_init__(self):
        pass