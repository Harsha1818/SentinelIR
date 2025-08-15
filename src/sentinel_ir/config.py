from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class NetworkCfg(BaseSettings):
    inbound_sub: str = Field(default="tcp://127.0.0.1:7001")
    intel_pub:   str = Field(default="tcp://127.0.0.1:7002")
    topic_in:    str = Field(default="traffic")
    topic_out:   str = Field(default="intel")

class DDoSCfg(BaseSettings):
    max_reqs: int = 100
    window_s: int = 10
    ban_seconds: int = 300

class LogCfg(BaseSettings):
    level: str = "INFO"
    json_logs: bool = False

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SIR_", env_file=".env", extra="ignore")
    network: NetworkCfg = NetworkCfg()
    detector_ddos: DDoSCfg = DDoSCfg()
    logging: LogCfg = LogCfg()
