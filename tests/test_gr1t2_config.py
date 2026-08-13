import json
import xml.etree.ElementTree as ET
from pathlib import Path


GMR_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = (
    GMR_ROOT
    / "general_motion_retargeting/ik_configs/smplx_to_gr1t2.json"
)
MJCF_PATH = (
    GMR_ROOT.parent
    / "GR00T-WholeBodyControl"
    / "gear_sonic/data/assets/robot_description/mjcf/gr1t2.xml"
)


def test_gr1t2_ik_frames_exist_in_canonical_mjcf():
    config = json.loads(CONFIG_PATH.read_text())
    body_names = {
        body.get("name") for body in ET.parse(MJCF_PATH).getroot().iter("body")
    }

    assert config["robot_root_name"] in body_names
    for table_name in ("ik_match_table1", "ik_match_table2"):
        assert set(config[table_name]).issubset(body_names)


def test_gr1t2_ik_tables_cover_minimum_whole_body_targets():
    config = json.loads(CONFIG_PATH.read_text())
    human_targets = {
        entry[0]
        for table_name in ("ik_match_table1", "ik_match_table2")
        for entry in config[table_name].values()
    }

    assert {
        "pelvis",
        "spine3",
        "left_foot",
        "right_foot",
        "left_wrist",
        "right_wrist",
    }.issubset(human_targets)
