"""OPS5 source/version and authority tests without rewriting historical OPS4 tests."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def load(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
class Ops5ActivationTests(unittest.TestCase):
    def setUp(self):
        self.state=load("operations/CURRENT.json")
        self.lanes=load("operations/LANES.json")
        self.registry=load("operations/CONTROL_SURFACE_REGISTRY.json")
        self.record=load("operations/work-items/OPS5-01.json")
    def test_exact_current_version_and_single_selector(self):
        self.assertEqual(self.state["system"],"OPS5")
        self.assertEqual(self.state["schema_version"],"5.0.0")
        self.assertIsInstance(self.state["state_revision"],int)
        self.assertGreaterEqual(self.state["state_revision"],614)
        self.assertEqual(self.state["canonical_door"],"operations/BOOTSTRAP.md")
        self.assertEqual(self.state["operating_contract"],"operations/OPERATING_CONTRACT.md")
        self.assertEqual(self.state["lane_registry"],"operations/LANES.json")
        self.assertEqual(self.lanes["schema_version"],"5.0.0")
        self.assertEqual(self.registry["schema_version"],"5.0.0")
        self.assertEqual(self.state["active_operations_work_item"],None)
        self.assertEqual(self.state["lanes"]["operations"]["work_item_id"],"OPS5-01")
        self.assertFalse(self.state["product_start_freeze"]["active"])
        selectors={(x["system"],x["path"]) for x in self.registry["surfaces"] if x.get("can_select_work")}
        self.assertEqual(selectors,{("AIOC","operations/BOOTSTRAP.md"),("AIOC","operations/CURRENT.json")})
    def test_completed_upgrade_record_and_resource_source(self):
        self.assertEqual(self.record["status"],"completed_verified")
        self.assertFalse(self.record["implementation_authority"])
        resource=self.state["research_resource"]
        self.assertEqual(resource["repository"],"cybalicistjt-stack/NCG")
        self.assertEqual(resource["source_commit"],self.record["resource_commit"])
        self.assertEqual(resource["entry"],"docs/ncg-brain/ops5/current/README.md")
        self.assertEqual(resource["engine"],"ncg_brain/current_corpus.py")
        self.assertEqual(resource["canonical_work_selector"],"operations/CURRENT.json")
        self.assertFalse(resource["executionAllowed"])
        self.assertFalse(resource["productAcceptanceCertified"])
        self.assertFalse(resource["mandatory_for_trivial_tasks"])
        self.assertEqual(resource["host_skill_installed"],"UNVERIFIED_OPTIONAL")
        self.assertEqual(resource["owner_utility_measurement"],"NOT_RUN")
    def test_product_lanes_remain_persistently_isolated(self):
        current=self.state["lanes"]
        persistent=["gpr","cwks","mtlc"]
        self.assertEqual(self.lanes["persistent_implementation_lanes"],persistent)
        for k in persistent:
            with self.subTest(lane=k):
                lane=current[k]
                self.assertIn(lane["state"],{"selected_not_started","in_progress","completed_verified"})
                self.assertTrue(lane["attempt_id"].startswith(lane["selected_work_item"]+"-attempt-"))
                checkpoint=load(lane["checkpoint_path"])
                for selected,record in (("selected_work_item","work_item_id"),("attempt_id","attempt_id"),("state","status"),("implementation_branch","implementation_branch"),("implementation_authority","implementation_authority")):
                    self.assertEqual(lane[selected],checkpoint[record])
                if lane["state"]=="in_progress":
                    self.assertTrue(lane["implementation_authority"])
                    self.assertTrue(lane["implementation_branch"])
                else:
                    self.assertFalse(lane["implementation_authority"])
                    self.assertIsNone(lane["implementation_branch"])
        self.assertEqual(len({current[k]["attempt_id"] for k in persistent}),len(persistent))
        branches=[current[k]["implementation_branch"] for k in persistent if current[k]["implementation_branch"]]
        self.assertEqual(len(branches),len(set(branches)))
    def test_current_source_is_not_empirical_certification(self):
        resource=self.state["research_resource"]
        self.assertEqual(resource["empirical_research_proofs"],"CASE_SPECIFIC_ONLY")
        self.assertIn("GitHub",resource["fallback"])
        door=(ROOT/"operations/BOOTSTRAP.md").read_text()
        contract=(ROOT/"operations/OPERATING_CONTRACT.md").read_text()
        self.assertIn("Operations V5",door)
        self.assertIn("Operations V5",contract)
        self.assertIn("CI is an **acceptance system, not a remote REPL**",door+contract)
        self.assertIn("blocked",door+contract)
        self.assertIn("research",door+contract)
        self.assertIn("not a new scheduler",contract)
    def test_inherited_guard_scripts_and_single_workflow(self):
        workflow=(ROOT/".github/workflows/validate-repository-health.yml").read_text()
        for p in ("scripts/validate_operations_v5.py","scripts/validate_ops5_semantic_surfaces.py",
                  "tests/control_plane/test_ops4_ci_guard.py"):
            with self.subTest(p=p):
                self.assertIn(p,workflow)
                self.assertTrue((ROOT/p).is_file())
        for p in ("scripts/ops4_execution_guard.py","scripts/ops4_ci_guard.py"):
            self.assertTrue((ROOT/p).is_file())
        self.assertIn("expected-head",workflow)
        self.assertIn("pull_request",workflow)
        self.assertNotIn("git push origin main",workflow)
    def test_mayday_on_demand_registration_preserves_authority(self):
        lane=self.state["lanes"]["mayday"]
        record=load(lane["checkpoint_path"])
        route=[x for x in self.lanes["lanes"] if x["id"]=="mayday"]
        self.assertEqual(len(route),1)
        self.assertEqual(route[0]["current_state_source"],"operations/CURRENT.json#/lanes/mayday")
        self.assertNotIn("mayday",self.lanes["persistent_implementation_lanes"])
        self.assertEqual(lane["selected_work_item"],record["work_item_id"])
        self.assertEqual(lane["attempt_id"],record["attempt_id"])
        self.assertFalse(lane["implementation_authority"])
        self.assertFalse(record["implementation_authority"])
        self.assertEqual(load("operations/work-items/MAYDAY-A03-A07.json")["authorized_milestones"],["MAYDAY-A03","MAYDAY-A04","MAYDAY-A05","MAYDAY-A06","MAYDAY-A07"])
        self.assertEqual(load("operations/work-items/MAYDAY-B01.json")["authorized_milestones"],["MAYDAY-B01"])
        self.assertEqual(load("operations/work-items/MAYDAY-B02.json")["authorized_milestones"],["MAYDAY-B02"])
        self.assertEqual(load("operations/work-items/MAYDAY-B03.json")["authorized_milestones"],["MAYDAY-B03"])
        self.assertEqual(load("operations/work-items/MAYDAY-B04.json")["authorized_milestones"],["MAYDAY-B04"])
        self.assertEqual(load("operations/work-items/MAYDAY-B05.json")["authorized_milestones"],["MAYDAY-B05"])
        self.assertEqual(load("operations/work-items/MAYDAY-B06.json")["authorized_milestones"],["MAYDAY-B06"])
        self.assertEqual(load("operations/work-items/MAYDAY-B07.json")["authorized_milestones"],["MAYDAY-B07"])
        self.assertEqual(load("operations/work-items/MAYDAY-B08.json")["authorized_milestones"],["MAYDAY-B08"])
        self.assertEqual(load("operations/work-items/MAYDAY-B09.json")["authorized_milestones"],["MAYDAY-B09"])
        self.assertEqual(load("operations/work-items/MAYDAY-B10.json")["authorized_milestones"],["MAYDAY-B10"])
        self.assertEqual(load("operations/work-items/MAYDAY-C01.json")["authorized_milestones"],["MAYDAY-C01"])
        self.assertEqual(load("operations/work-items/MAYDAY-C02.json")["authorized_milestones"],["MAYDAY-C02"])
        self.assertEqual(load("operations/work-items/MAYDAY-C03.json")["authorized_milestones"],["MAYDAY-C03"])
        self.assertEqual(load("operations/work-items/MAYDAY-C04.json")["authorized_milestones"],["MAYDAY-C04"])
        self.assertEqual(load("operations/work-items/MAYDAY-C05.json")["authorized_milestones"],["MAYDAY-C05"])
        self.assertEqual(load("operations/work-items/MAYDAY-C06.json")["authorized_milestones"],["MAYDAY-C06"])
        self.assertEqual(load("operations/work-items/MAYDAY-C07.json")["authorized_milestones"],["MAYDAY-C07"])
        self.assertEqual(load("operations/work-items/MAYDAY-C08.json")["authorized_milestones"],["MAYDAY-C08"])
        self.assertEqual(load("operations/work-items/MAYDAY-C09.json")["authorized_milestones"],["MAYDAY-C09"])
        self.assertEqual(load("operations/work-items/MAYDAY-C10.json")["authorized_milestones"],["MAYDAY-C10"])
        self.assertEqual(load("operations/work-items/MAYDAY-D01.json")["authorized_milestones"],["MAYDAY-D01"])
        self.assertEqual(load("operations/work-items/MAYDAY-D02.json")["authorized_milestones"],["MAYDAY-D02"])
        self.assertEqual(load("operations/work-items/MAYDAY-D03.json")["authorized_milestones"],["MAYDAY-D03"])
        self.assertEqual(load("operations/work-items/MAYDAY-D04.json")["authorized_milestones"],["MAYDAY-D04"])
        self.assertEqual(load("operations/work-items/MAYDAY-D05.json")["authorized_milestones"],["MAYDAY-D05"])
        d06=load("operations/work-items/MAYDAY-D06.json")
        self.assertEqual(d06["authorized_milestones"],["MAYDAY-D06"])
        d07=load("operations/work-items/MAYDAY-D07.json")
        self.assertEqual(d07["authorized_milestones"],["MAYDAY-D07"])
        self.assertEqual(d07["registration"]["predecessor"],"MAYDAY-D06")
        self.assertEqual(d07["registration"]["d06_ncg_closeout"],"ee172d3d761713932fd20650176bc8783dc70bdd")
        self.assertEqual(d07["registration"]["d06_mayday_closeout"],"fccdc1476605e4859323d4f71f78413bf5d0cb9b")
        self.assertEqual(d07["successor_preflight"]["next"],"MAYDAY-D08")
        self.assertEqual(d06["registration"]["d05_ncg_closeout"],"09280e9b2b95748148dd40734cfa1e07a4db45de")
        self.assertTrue(d07["successor_preflight"]["enabled"])
        self.assertTrue(d07["successor_preflight"]["merge_requires_next_owner_continue"])
        self.assertEqual(record["authorized_milestones"],["MAYDAY-D08"])
        self.assertEqual(record["registration"]["predecessor"],"MAYDAY-D07")
        self.assertEqual(record["registration"]["d07_ncg_closeout"],"1b1883dbc1081316749c3b8534b4ef8b44d8f372")
        self.assertEqual(record["registration"]["d07_mayday_closeout"],"38251c14527da9df4980e27cace7c864c32851b9")
        self.assertEqual(record["registration"]["d07_evidence_blob"],"953c61288ad42c7303469084e8c6b094f38da694")
        self.assertEqual(record["registration"]["d07_migrations_blob"],"43143baf2ba07141fd1e4873ecc87d6e491ebb8f")
        self.assertFalse(record["successor_preflight"]["enabled"])
        self.assertIsNone(record["successor_preflight"]["next"])
        self.assertTrue(record["successor_preflight"]["merge_requires_next_owner_continue"])
        self.assertTrue(record["successor_preflight"]["no_pending_ready"])
        self.assertEqual(record["owner_resource_approval"],d07["owner_resource_approval"])
        pilot=record["controlled_pilot"]
        registration=record["project_registration"]
        self.assertEqual(lane["project_registration"],"private_metadata_only")
        self.assertEqual(registration["owner_requested_entries"],4)
        apps=record["application_pilot"]
        self.assertEqual(lane["application_scope"],apps["id"])
        self.assertEqual(apps["registered_batch_size"],4)
        self.assertEqual(apps["entry"],"D08_PILOT.md")
        for key in ("private_only","owner_task_required","verified_source_required","independent_readback","offline_validation"):
            self.assertTrue(apps[key])
        for key in ("integration_counts","automatic_development","game_defaults","external_actions","other_lane_writes","paid","publication","certification"):
            self.assertFalse(apps[key])
        archive=record["owner_handoff_archive"]
        self.assertEqual(lane["handoff_scope"],"two_private_originals")
        self.assertEqual(archive["maximum_originals"],2)
        for key in ("private_only","preserve_originals","independent_readback","deduplicate"):
            self.assertTrue(archive[key])
        for key in ("execution","source_migration","activation","publication","new_infrastructure"):
            self.assertFalse(archive[key])
        self.assertTrue(registration["independent_readback"])
        for key in ("activation","source_migration","implementation","capacity_credit","other_lane_writes"):
            self.assertFalse(registration[key])
        self.assertEqual(lane["pilot_scope"],pilot["id"])
        self.assertEqual(pilot["entry"],"D08_PILOT.md")
        for key in ("owner_game_request","independent_git_readback","private_only","real_evidence_only"):
            self.assertTrue(pilot[key])
        for key in ("automatic_activation","dormant_resume","new_infrastructure","publication","final_certification"):
            self.assertFalse(pilot[key])
        self.assertEqual(pilot["allowed_routes"],["active_continue","new_initial_plan","explicit_planned_start"])
        self.assertEqual(record["owner_resource_approval"]["max_paid_spend_usd"],0)
        self.assertFalse(lane["implementation_authority"])
        self.assertEqual(record["startup"]["canonical_selector"],"operations/CURRENT.json")
        self.assertEqual(record["startup"]["work_item"],lane["checkpoint_path"])
        self.assertEqual(record["startup"]["initial_bootstrap_target_tokens"],5000)
        self.assertEqual(record["progress_record"]["disposition"],"execution_evidence_not_authority")
        external=[x for x in self.registry["surfaces"] if x["system"]=="NCG" and x["path"].startswith("Mayday/")]
        self.assertTrue(external)
        self.assertTrue(all(not x["can_select_work"] for x in external))
if __name__=="__main__":
    unittest.main()
