import base64
from datetime import timedelta
from pathlib import Path

from odoo import Command, api, fields, models, _


TEAM_MEMBERS = [
    {
        "key": "khadim_ndiaye",
        "name": "Khadim Ndiaye",
        "email": "khadim.ndiaye@demo.lerendezvous.sn",
        "job_title": "Gérant",
        "department": "direction",
        "groups": ["base.group_user", "point_of_sale.group_pos_manager", "sales_team.group_sale_manager", "purchase.group_purchase_manager", "stock.group_stock_manager", "mrp.group_mrp_manager", "hr.group_hr_user"],
        "phone": "+221 77 410 11 01",
    },
    {
        "key": "awa_diop",
        "name": "Awa Diop",
        "email": "awa.diop@demo.lerendezvous.sn",
        "job_title": "Directrice des opérations",
        "department": "direction",
        "groups": ["base.group_user", "point_of_sale.group_pos_manager", "stock.group_stock_manager", "mrp.group_mrp_user"],
        "phone": "+221 77 410 11 02",
        "manager": "khadim_ndiaye",
    },
    {
        "key": "fatou_ba",
        "name": "Fatou Bâ",
        "email": "fatou.ba@demo.lerendezvous.sn",
        "job_title": "Finance et banques",
        "department": "direction",
        "groups": ["base.group_user", "account.group_account_invoice", "point_of_sale.group_pos_manager"],
        "phone": "+221 77 410 11 03",
        "manager": "khadim_ndiaye",
    },
    {
        "key": "ousmane_fall",
        "name": "Ousmane Fall",
        "email": "ousmane.fall@demo.lerendezvous.sn",
        "job_title": "Achats et approvisionnement",
        "department": "b2b",
        "groups": ["base.group_user", "purchase.group_purchase_user", "stock.group_stock_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 04",
        "manager": "awa_diop",
    },
    {
        "key": "mame_diarra_fall",
        "name": "Mame Diarra Fall",
        "email": "mame.diarra.fall@demo.lerendezvous.sn",
        "job_title": "Cheffe de salle",
        "department": "salle",
        "groups": ["base.group_user", "point_of_sale.group_pos_manager"],
        "phone": "+221 77 410 11 05",
        "manager": "awa_diop",
        "pin": "1105",
        "barcode": "LDV1105",
        "pos_role": "advanced",
    },
    {
        "key": "ibrahima_sarr",
        "name": "Ibrahima Sarr",
        "email": "ibrahima.sarr@demo.lerendezvous.sn",
        "job_title": "Serveur",
        "department": "salle",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 06",
        "manager": "mame_diarra_fall",
        "pin": "1106",
        "barcode": "LDV1106",
        "pos_role": "basic",
    },
    {
        "key": "amy_ndao",
        "name": "Amy Ndao",
        "email": "amy.ndao@demo.lerendezvous.sn",
        "job_title": "Serveuse",
        "department": "salle",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 07",
        "manager": "mame_diarra_fall",
        "pin": "1107",
        "barcode": "LDV1107",
        "pos_role": "basic",
    },
    {
        "key": "cheikh_seck",
        "name": "Cheikh Seck",
        "email": "cheikh.seck@demo.lerendezvous.sn",
        "job_title": "Serveur",
        "department": "salle",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 08",
        "manager": "mame_diarra_fall",
        "pin": "1108",
        "barcode": "LDV1108",
        "pos_role": "basic",
    },
    {
        "key": "coumba_gueye",
        "name": "Coumba Gueye",
        "email": "coumba.gueye@demo.lerendezvous.sn",
        "job_title": "Hôtesse et caisse restaurant",
        "department": "salle",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 09",
        "manager": "mame_diarra_fall",
        "pin": "1109",
        "barcode": "LDV1109",
        "pos_role": "minimal",
    },
    {
        "key": "marieme_sy",
        "name": "Marième Sy",
        "email": "marieme.sy@demo.lerendezvous.sn",
        "job_title": "Responsable bar signature",
        "department": "bar",
        "groups": ["base.group_user", "point_of_sale.group_pos_manager"],
        "phone": "+221 77 410 11 10",
        "manager": "awa_diop",
        "pin": "1110",
        "barcode": "LDV1110",
        "pos_role": "advanced",
    },
    {
        "key": "pape_moussa_ndiaye",
        "name": "Pape Moussa Ndiaye",
        "email": "pape.moussa.ndiaye@demo.lerendezvous.sn",
        "job_title": "Barman",
        "department": "bar",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 11",
        "manager": "marieme_sy",
        "pin": "1111",
        "barcode": "LDV1111",
        "pos_role": "basic",
    },
    {
        "key": "sokhna_kane",
        "name": "Sokhna Kane",
        "email": "sokhna.kane@demo.lerendezvous.sn",
        "job_title": "Caissière bar",
        "department": "bar",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 12",
        "manager": "marieme_sy",
        "pin": "1112",
        "barcode": "LDV1112",
        "pos_role": "minimal",
    },
    {
        "key": "mamadou_cisse",
        "name": "Mamadou Cissé",
        "email": "mamadou.cisse@demo.lerendezvous.sn",
        "job_title": "Chef de cuisine",
        "department": "cuisine",
        "groups": ["base.group_user", "point_of_sale.group_pos_user", "stock.group_stock_user"],
        "phone": "+221 77 410 11 13",
        "manager": "awa_diop",
    },
    {
        "key": "ndeye_khady_lo",
        "name": "Ndèye Khady Lo",
        "email": "ndeye.khady.lo@demo.lerendezvous.sn",
        "job_title": "Sous-cheffe",
        "department": "cuisine",
        "groups": ["base.group_user", "point_of_sale.group_pos_user", "stock.group_stock_user"],
        "phone": "+221 77 410 11 14",
        "manager": "mamadou_cisse",
    },
    {
        "key": "abdou_aziz_ba",
        "name": "Abdou Aziz Ba",
        "email": "abdou.aziz.ba@demo.lerendezvous.sn",
        "job_title": "Commis chaud",
        "department": "cuisine",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 15",
        "manager": "mamadou_cisse",
    },
    {
        "key": "oumar_faye",
        "name": "Oumar Faye",
        "email": "oumar.faye@demo.lerendezvous.sn",
        "job_title": "Commis froid et desserts",
        "department": "cuisine",
        "groups": ["base.group_user", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 16",
        "manager": "mamadou_cisse",
    },
    {
        "key": "astou_mbaye",
        "name": "Astou Mbaye",
        "email": "astou.mbaye@demo.lerendezvous.sn",
        "job_title": "Entretien salle",
        "department": "hygiene",
        "groups": ["base.group_user"],
        "phone": "+221 77 410 11 17",
        "manager": "awa_diop",
    },
    {
        "key": "binta_sene",
        "name": "Binta Sène",
        "email": "binta.sene@demo.lerendezvous.sn",
        "job_title": "Hygiène cuisine",
        "department": "hygiene",
        "groups": ["base.group_user"],
        "phone": "+221 77 410 11 18",
        "manager": "mamadou_cisse",
    },
    {
        "key": "serigne_dia",
        "name": "Serigne Dia",
        "email": "serigne.dia@demo.lerendezvous.sn",
        "job_title": "Commercial B2B",
        "department": "b2b",
        "groups": ["base.group_user", "sales_team.group_sale_salesman", "point_of_sale.group_pos_user"],
        "phone": "+221 77 410 11 19",
        "manager": "awa_diop",
    },
    {
        "key": "lamine_gomis",
        "name": "Lamine Gomis",
        "email": "lamine.gomis@demo.lerendezvous.sn",
        "job_title": "Planification fabrication",
        "department": "b2b",
        "groups": ["base.group_user", "mrp.group_mrp_user", "stock.group_stock_user"],
        "phone": "+221 77 410 11 20",
        "manager": "awa_diop",
    },
    {
        "key": "rokhaya_diallo",
        "name": "Rokhaya Diallo",
        "email": "rokhaya.diallo@demo.lerendezvous.sn",
        "job_title": "Responsable atelier et qualité",
        "department": "b2b",
        "groups": ["base.group_user", "mrp.group_mrp_user", "stock.group_stock_user"],
        "phone": "+221 77 410 11 21",
        "manager": "lamine_gomis",
    },
    {
        "key": "khady_sarr",
        "name": "Khady Sarr",
        "email": "khady.sarr@demo.lerendezvous.sn",
        "job_title": "Formatrice culinaire",
        "department": "academie",
        "groups": ["base.group_user", "sales_team.group_sale_salesman"],
        "phone": "+221 77 410 11 22",
        "manager": "awa_diop",
    },
]

SUPPLIERS = [
    {"key": "ndar_mareye", "name": "Poissonnerie Ndar Mareye", "email": "contact@demo.ndarmareye.sn", "phone": "+221 33 820 11 01", "street": "Quai de pêche, Saint-Louis"},
    {"key": "niayes_fraicheur", "name": "Ferme Niayes Fraîcheur", "email": "contact@demo.niayesfraicheur.sn", "phone": "+221 33 820 11 02", "street": "Zone maraîchère des Niayes"},
    {"key": "teranga_epices", "name": "Teranga Épices", "email": "contact@demo.terangaepices.sn", "phone": "+221 33 820 11 03", "street": "Marché Kermel, Dakar"},
    {"key": "riz_fleuve", "name": "Riz du Fleuve Distribution", "email": "contact@demo.rizdufleuve.sn", "phone": "+221 33 820 11 04", "street": "Route de Richard Toll"},
    {"key": "casamance_fruits", "name": "Verger Casamance Fruits", "email": "contact@demo.casamancefruits.sn", "phone": "+221 33 820 11 05", "street": "Ziguinchor"},
    {"key": "dakar_emballages", "name": "Dakar Emballages", "email": "contact@demo.dakaremballages.sn", "phone": "+221 33 820 11 06", "street": "Zone industrielle, Hann"},
    {"key": "baobab_hygiene", "name": "Hygiène Baobab Pro", "email": "contact@demo.baobabhygiene.sn", "phone": "+221 33 820 11 07", "street": "Sicap Liberté"},
]

B2B_CUSTOMERS = [
    {"key": "hotel_teranga_palace", "name": "Hôtel Teranga Palace", "email": "achat@demo.hotelterangapalace.sn", "phone": "+221 33 840 11 01", "street": "Corniche Ouest, Dakar"},
    {"key": "ngor_horizon", "name": "Résidence Ngor Horizon", "email": "achats@demo.ngorhorizon.sn", "phone": "+221 33 840 11 02", "street": "Ngor Almadies"},
    {"key": "almadies_saveurs", "name": "Restaurant Almadies Saveurs", "email": "appro@demo.almadiessaveurs.sn", "phone": "+221 33 840 11 03", "street": "Route des Almadies"},
    {"key": "sine_saloum", "name": "Auberge Sine Saloum", "email": "gestion@demo.sinesaloum.sn", "phone": "+221 33 840 11 04", "street": "Toubacouta"},
    {"key": "baobab_events", "name": "Traiteur Baobab Events", "email": "commercial@demo.baobabevents.sn", "phone": "+221 33 840 11 05", "street": "Sacré-Cœur 3"},
]

PORTAL_CUSTOMERS = [
    {"key": "sokhna_diallo", "name": "Sokhna Diallo", "email": "sokhna.diallo@demo.lerendezvous.sn", "phone": "+221 77 510 11 01"},
    {"key": "moussa_ndiour", "name": "Moussa Ndiour", "email": "moussa.ndiour@demo.lerendezvous.sn", "phone": "+221 77 510 11 02"},
    {"key": "adja_ndour", "name": "Adja Ndour", "email": "adja.ndour@demo.lerendezvous.sn", "phone": "+221 77 510 11 03"},
]


class LerDvDemoLoader(models.AbstractModel):
    _name = "lerdv.demo.loader"
    _description = "Chargeur de démonstration Le Rendez Vous"

    DEMO_MODULE = "lerendeezvous_demo_suite"
    INTERNAL_PASSWORD = "Teranga2026!"
    CLIENT_PASSWORD = "Client2026!"
    USER_CREATE_CONTEXT = {
        "no_reset_password": True,
        "mail_create_nolog": True,
        "mail_notrack": True,
        "mail_create_nosubscribe": True,
        "mail_auto_subscribe_no_notify": True,
        "mail_notify_force_send": False,
        "mail_notify_noemail": True,
        "mail_post_autofollow": False,
        "tracking_disable": True,
        "knowledge_skip_onboarding_article": True,
    }

    def load_full_demo(self):
        self = self.sudo().with_context(**self.USER_CREATE_CONTEXT)
        self.reset_demo_data()
        self._ensure_french_language()
        company = self._ensure_company()
        accounts = self._ensure_accounts(company)
        journals = self._ensure_journals(company, accounts)
        users = self._ensure_team(company)
        partners = self._ensure_partners(company)
        catalog = self._ensure_catalog(company, partners)
        pos_data = self._ensure_pos_setup(company, journals, users, catalog)
        self._ensure_replenishment_demo(pos_data, users, catalog)
        sales_data = self._ensure_b2b_demo(company, users, partners, catalog)
        course_data = self._ensure_course_demo(company, users, partners)
        self._ensure_website_demo(company, partners, catalog, course_data)
        self._ensure_knowledge_demo(company, users, partners, catalog, pos_data, sales_data, course_data)
        self._finalize_demo_layout(pos_data)
        self.env["ir.config_parameter"].sudo().set_param("lerdv.demo_suite.loaded", "1")
        return True

    def reset_demo_data(self):
        self._close_demo_pos_sessions()
        for suffix in [
            "sale_order_hotel_teranga",
            "sale_order_ngor_horizon",
            "sale_order_web_bissap",
            "sale_order_event_thieb",
            "sale_order_event_mocktail",
            "replenishment_poisson_rupture",
            "pos_bar_halal_lounge",
            "floor_patio",
            "patio_t5",
            "patio_t6",
            "delivery_order_pending_1",
            "delivery_order_pending_2",
            "delivery_order_done_1",
            "delivery_rider_moussa",
            "delivery_rider_fallou",
            "delivery_zone_ngor",
            "delivery_zone_plateau",
        ]:
            record = self._ref(suffix)
            if not record:
                continue
            if record._name == "sale.order":
                self._reset_sale_order(record)
            elif record._name == "pos.order":
                if hasattr(record, "action_pos_order_cancel"):
                    record.action_pos_order_cancel()
                record.unlink()
            else:
                record.unlink()
        return True

    def _close_demo_pos_sessions(self):
        session_model = self.env["pos.session"].sudo()
        sessions = session_model.search(
            [
                ("config_id.name", "in", ["Restaurant Salle", "Bar Signature", "Bar Halal Lounge"]),
                ("state", "in", ["opening_control", "opened", "closing_control"]),
            ]
        )
        for session in sessions:
            if session.state == "opening_control":
                session.set_opening_control(0, "")
            if session.state == "opened":
                session.action_pos_session_closing_control()
            elif session.state == "closing_control":
                session.action_pos_session_close()

    def replay_demo(self):
        return self.load_full_demo()

    # -------------------------------------------------------------------------
    # Base helpers
    # -------------------------------------------------------------------------

    def _module_path(self):
        return Path(__file__).resolve().parents[1]

    def _image_b64(self, filename):
        data = (self._module_path() / "static" / "demo" / "img" / filename).read_bytes()
        return base64.b64encode(data)

    def _ensure_french_language(self):
        self.env["res.lang"].sudo()._activate_lang("fr_FR")

    def _ref(self, suffix):
        try:
            return self.env.ref(f"{self.DEMO_MODULE}.{suffix}", raise_if_not_found=False)
        except (KeyError, ValueError):
            return False

    def _ensure_xmlid(self, record, suffix):
        imd = self.env["ir.model.data"].sudo()
        existing = imd.search([("module", "=", self.DEMO_MODULE), ("name", "=", suffix)], limit=1)
        values = {
            "module": self.DEMO_MODULE,
            "name": suffix,
            "model": record._name,
            "res_id": record.id,
            "noupdate": True,
        }
        if existing:
            existing.write(values)
        else:
            imd.create(values)
        return record

    def _upsert(self, model_name, suffix, values, unique_domain=None, context=None):
        model = self.env[model_name].sudo()
        if context:
            model = model.with_context(**context)
        record = self._ref(suffix)
        if record and record._name != model_name:
            record = model.browse()
        if not record and unique_domain:
            record = model.search(unique_domain, limit=1)
        if record:
            record.write(values)
        else:
            record = model.create(values)
        return self._ensure_xmlid(record, suffix)

    def _ensure_attachment(self, suffix, name, filename, res_model=False, res_id=False):
        attachment = self._upsert(
            "ir.attachment",
            suffix,
            {
                "name": name,
                "type": "binary",
                "datas": self._image_b64(filename),
                "mimetype": "image/svg+xml",
                "res_model": res_model or False,
                "res_id": res_id or 0,
            },
        )
        return attachment

    def _ensure_knowledge_cover(self, suffix, filename, label):
        attachment = self._ensure_attachment(f"{suffix}_attachment", label, filename)
        return self._upsert("knowledge.cover", f"{suffix}_cover", {"attachment_id": attachment.id})

    def _ensure_knowledge_favorites(self, articles, users_to_pin):
        favorite_model = self.env["knowledge.article.favorite"].sudo()
        for sequence, article in enumerate(articles, start=1):
            for user in users_to_pin:
                if not user or user.share:
                    continue
                favorite = favorite_model.search(
                    [("article_id", "=", article.id), ("user_id", "=", user.id)],
                    limit=1,
                )
                if favorite:
                    favorite.write({"sequence": sequence})
                else:
                    favorite_model.with_user(user).create(
                        {
                            "article_id": article.id,
                            "user_id": user.id,
                            "sequence": sequence,
                        }
                    )

    def _country_sn(self):
        return self.env["res.country"].search([("code", "=", "SN")], limit=1)

    def _currency_xof(self):
        return self.env["res.currency"].search([("name", "=", "XOF")], limit=1)

    def _group(self, xmlid):
        return self.env.ref(xmlid)

    def _is_module_installed(self, module_name):
        return bool(self.env["ir.module.module"].sudo().search([("name", "=", module_name), ("state", "=", "installed")], limit=1))

    def _uom_ref(self, xmlid, fallback_name=False):
        uom = self.env.ref(xmlid, raise_if_not_found=False)
        if uom:
            return uom
        if fallback_name:
            return self.env["uom.uom"].search([("name", "=", fallback_name)], limit=1)
        return self.env["uom.uom"]

    def _pos_default_screen_value(self):
        field = self.env["pos.config"]._fields.get("default_screen")
        if not field:
            return False
        selection = field.selection
        if callable(selection):
            selection = selection(self.env["pos.config"])
        selection_keys = [key for key, _label in (selection or [])]
        if "tables" in selection_keys:
            return "tables"
        if "floor" in selection_keys:
            return "floor"
        if "register" in selection_keys:
            return "register"
        return selection_keys[0] if selection_keys else False

    # -------------------------------------------------------------------------
    # Company / finance
    # -------------------------------------------------------------------------

    def _ensure_company(self):
        company = self.env.company.sudo()
        country = self._country_sn()
        currency = self._currency_xof()
        values = {
            "name": "Le Rendez Vous",
            "email": "bonjour@demo.lerendezvous.sn",
            "phone": "+221 33 860 00 01",
            "website": "https://demo.lerendezvous.sn",
            "street": "Corniche des Almadies",
            "city": "Dakar",
            "country_id": country.id if country else False,
            "currency_id": currency.id if currency else company.currency_id.id,
            "partner_id": company.partner_id.id,
        }
        company.write(values)
        partner_vals = {
            "name": "Le Rendez Vous",
            "email": "bonjour@demo.lerendezvous.sn",
            "phone": "+221 33 860 00 01",
            "street": "Corniche des Almadies",
            "city": "Dakar",
            "country_id": country.id if country else False,
        }
        if "partner_latitude" in company.partner_id._fields:
            partner_vals["partner_latitude"] = 14.72846
        if "partner_longitude" in company.partner_id._fields:
            partner_vals["partner_longitude"] = -17.51557
        company.partner_id.write(partner_vals)
        self._ensure_xmlid(company, "company_le_rendez_vous")
        return company

    def _ensure_account(self, company, suffix, code, name, account_type, reconcile=False):
        return self._upsert(
            "account.account",
            suffix,
            {
                "name": name,
                "code": code,
                "account_type": account_type,
                "company_ids": [Command.set([company.id])],
                "reconcile": reconcile,
            },
            unique_domain=[("code", "=", code), ("company_ids", "in", company.id)],
        )

    def _ensure_journal(self, suffix, values, unique_domain):
        journal_model = self.env["account.journal"].sudo()
        record = self._ref(suffix)
        if not record:
            record = journal_model.search(unique_domain, limit=1)
        if record:
            write_vals = dict(values)
            write_vals.pop("type", None)
            record.write(write_vals)
            return self._ensure_xmlid(record, suffix)
        return self._upsert("account.journal", suffix, values, unique_domain=unique_domain)

    def _ensure_accounts(self, company):
        return {
            "cash_restaurant": self._ensure_account(company, "account_cash_restaurant", "571100", "Caisse Restaurant", "asset_cash"),
            "cash_bar": self._ensure_account(company, "account_cash_bar", "571200", "Caisse Bar", "asset_cash"),
            "bank_teranga": self._ensure_account(company, "account_bank_teranga", "512100", "Banque Teranga", "asset_cash"),
            "wave": self._ensure_account(company, "account_wave_business", "512200", "Wave Business", "asset_cash"),
            "orange": self._ensure_account(company, "account_orange_money", "512300", "Orange Money Pro", "asset_cash"),
            "receivable": self._ensure_account(company, "account_receivable_b2b", "411100", "Clients B2B", "asset_receivable", reconcile=True),
            "payable": self._ensure_account(company, "account_payable_suppliers", "401100", "Fournisseurs", "liability_payable", reconcile=True),
            "income_food": self._ensure_account(company, "account_income_food", "706100", "Ventes restauration", "income"),
            "income_drinks": self._ensure_account(company, "account_income_drinks", "706200", "Ventes bar signature", "income"),
            "income_b2b": self._ensure_account(company, "account_income_b2b", "706300", "Ventes B2B", "income"),
            "income_courses": self._ensure_account(company, "account_income_courses", "706400", "Cours de cuisine", "income"),
            "expense_raw": self._ensure_account(company, "account_expense_raw", "601100", "Achats matières premières", "expense_direct_cost"),
            "expense_pack": self._ensure_account(company, "account_expense_pack", "606300", "Achats emballages", "expense"),
            "expense_hygiene": self._ensure_account(company, "account_expense_hygiene", "606800", "Produits d'hygiène", "expense"),
        }

    def _ensure_journals(self, company, accounts):
        journals = {
            "bank_teranga": self._ensure_journal("journal_banque_teranga", {"name": "Banque Teranga", "code": "BTRG", "type": "bank", "company_id": company.id, "default_account_id": accounts["bank_teranga"].id}, [("code", "=", "BTRG"), ("company_id", "=", company.id)]),
            "wave": self._ensure_journal("journal_wave_business", {"name": "Wave Business", "code": "WAVE", "type": "bank", "company_id": company.id, "default_account_id": accounts["wave"].id}, [("code", "=", "WAVE"), ("company_id", "=", company.id)]),
            "orange": self._ensure_journal("journal_orange_money", {"name": "Orange Money Pro", "code": "OMPR", "type": "bank", "company_id": company.id, "default_account_id": accounts["orange"].id}, [("code", "=", "OMPR"), ("company_id", "=", company.id)]),
            "cash_restaurant": self._ensure_journal("journal_caisse_restaurant", {"name": "Caisse Restaurant", "code": "CRES", "type": "cash", "company_id": company.id, "default_account_id": accounts["cash_restaurant"].id}, [("code", "=", "CRES"), ("company_id", "=", company.id)]),
            "cash_bar": self._ensure_journal("journal_caisse_bar", {"name": "Caisse Bar", "code": "CBAR", "type": "cash", "company_id": company.id, "default_account_id": accounts["cash_bar"].id}, [("code", "=", "CBAR"), ("company_id", "=", company.id)]),
        }
        return journals

    def _ensure_payment_method(self, company, suffix, name, journal=False, receivable=False, is_cash=False):
        values = {
            "name": name,
            "company_id": company.id,
            "journal_id": journal.id if journal else False,
            "split_transactions": False if journal else True,
            "receivable_account_id": receivable.id if receivable else False,
        }
        if journal:
            values["outstanding_account_id"] = journal.default_account_id.id
        return self._upsert("pos.payment.method", suffix, values, unique_domain=[("name", "=", name), ("company_id", "=", company.id)])

    # -------------------------------------------------------------------------
    # Team / partners
    # -------------------------------------------------------------------------

    def _ensure_team(self, company):
        department_map = {}
        for key, name in {
            "direction": "Direction",
            "salle": "Salle",
            "bar": "Bar signature",
            "cuisine": "Cuisine",
            "hygiene": "Hygiène et entretien",
            "b2b": "B2B et fabrication",
            "academie": "Académie culinaire",
        }.items():
            department_map[key] = self._upsert("hr.department", f"department_{key}", {"name": name, "company_id": company.id})

        users = {}
        employees = {}
        for member in TEAM_MEMBERS:
            groups = [self._group(xmlid).id for xmlid in member["groups"]]
            user = self._upsert(
                "res.users",
                f"user_{member['key']}",
                {
                    "name": member["name"],
                    "login": member["email"],
                    "email": member["email"],
                    "lang": "fr_FR",
                    "tz": "Africa/Dakar",
                    "company_id": company.id,
                    "company_ids": [Command.set([company.id])],
                    "notification_type": "inbox",
                    "password": self.INTERNAL_PASSWORD,
                    "avatar_1920": self._image_b64("team_member.svg"),
                    "group_ids": [Command.set(groups)],
                },
                unique_domain=[("login", "=", member["email"])],
                context=self.USER_CREATE_CONTEXT,
            )
            partner_vals = {
                "email": member["email"],
                "phone": member["phone"],
                "street": "Corniche des Almadies",
                "city": "Dakar",
                "country_id": self._country_sn().id if self._country_sn() else False,
            }
            if "mobile" in user.partner_id._fields:
                partner_vals["mobile"] = member["phone"]
            user.partner_id.write(partner_vals)
            employee = self._upsert(
                "hr.employee",
                f"employee_{member['key']}",
                {
                    "name": member["name"],
                    "company_id": company.id,
                    "user_id": user.id,
                    "department_id": department_map[member["department"]].id,
                    "job_title": member["job_title"],
                    "work_email": member["email"],
                    "mobile_phone": member["phone"],
                    "work_phone": member["phone"],
                    "pin": member.get("pin"),
                    "barcode": member.get("barcode"),
                    "image_1920": self._image_b64("team_member.svg"),
                },
                unique_domain=[("user_id", "=", user.id)],
            )
            users[member["key"]] = user
            employees[member["key"]] = employee

        for member in TEAM_MEMBERS:
            manager_key = member.get("manager")
            if manager_key:
                employees[member["key"]].parent_id = employees[manager_key].id

        department_map["direction"].manager_id = employees["khadim_ndiaye"].id
        department_map["salle"].manager_id = employees["mame_diarra_fall"].id
        department_map["bar"].manager_id = employees["marieme_sy"].id
        department_map["cuisine"].manager_id = employees["mamadou_cisse"].id
        department_map["hygiene"].manager_id = employees["astou_mbaye"].id
        department_map["b2b"].manager_id = employees["lamine_gomis"].id
        department_map["academie"].manager_id = employees["khady_sarr"].id

        return {
            "users": users,
            "employees": employees,
            "departments": department_map,
        }

    def _ensure_partner(self, suffix, name, email, phone, street, company, is_company=True, role=False):
        partner_vals = {
            "name": name,
            "email": email,
            "phone": phone,
            "street": street,
            "city": "Dakar",
            "country_id": self._country_sn().id if self._country_sn() else False,
            "company_id": company.id,
            "company_type": "company" if is_company else "person",
        }
        if "mobile" in self.env["res.partner"]._fields and not is_company:
            partner_vals["mobile"] = phone
        if role == "customer":
            partner_vals.update({"customer_rank": 1, "supplier_rank": 0})
        elif role == "supplier":
            partner_vals.update({"customer_rank": 0, "supplier_rank": 1})
        elif role == "both":
            partner_vals.update({"customer_rank": 1, "supplier_rank": 1})
        if "partner_role" in self.env["res.partner"]._fields and role in {"customer", "supplier", "both"}:
            partner_vals["partner_role"] = role
        return self._upsert("res.partner", suffix, partner_vals, unique_domain=[("email", "=", email)])

    def _ensure_portal_user(self, company, partner):
        portal_group = self._group("base.group_portal")
        user = self._upsert(
            "res.users",
            f"portal_{partner.email.replace('@', '_').replace('.', '_')}",
            {
                "name": partner.name,
                "login": partner.email,
                "email": partner.email,
                "lang": "fr_FR",
                "tz": "Africa/Dakar",
                "company_id": company.id,
                "company_ids": [Command.set([company.id])],
                "partner_id": partner.id,
                "group_ids": [Command.set([portal_group.id])],
                "notification_type": "email",
                "password": self.CLIENT_PASSWORD,
            },
            unique_domain=[("login", "=", partner.email)],
            context=self.USER_CREATE_CONTEXT,
        )
        return user

    def _ensure_partners(self, company):
        suppliers = {}
        for supplier in SUPPLIERS:
            suppliers[supplier["key"]] = self._ensure_partner(
                f"partner_supplier_{supplier['key']}",
                supplier["name"],
                supplier["email"],
                supplier["phone"],
                supplier["street"],
                company,
                role="supplier",
            )

        customers = {}
        for customer in B2B_CUSTOMERS:
            customers[customer["key"]] = self._ensure_partner(
                f"partner_b2b_{customer['key']}",
                customer["name"],
                customer["email"],
                customer["phone"],
                customer["street"],
                company,
                role="customer",
            )

        portal_partners = {}
        portal_users = {}
        for customer in PORTAL_CUSTOMERS:
            partner = self._ensure_partner(
                f"partner_portal_{customer['key']}",
                customer["name"],
                customer["email"],
                customer["phone"],
                "Résidence de démonstration, Dakar",
                company,
                is_company=False,
                role="customer",
            )
            portal_partners[customer["key"]] = partner
            portal_users[customer["key"]] = self._ensure_portal_user(company, partner)

        return {
            "suppliers": suppliers,
            "customers": customers,
            "portal_partners": portal_partners,
            "portal_users": portal_users,
        }

    # -------------------------------------------------------------------------
    # Catalog / stock / website
    # -------------------------------------------------------------------------

    def _ensure_product_category(self, suffix, name, parent=False):
        return self._upsert(
            "product.category",
            suffix,
            {"name": name, "parent_id": parent.id if parent else False},
            unique_domain=[("name", "=", name)],
        )

    def _ensure_pos_category(self, suffix, name, parent=False, color=0):
        return self._upsert(
            "pos.category",
            suffix,
            {"name": name, "parent_id": parent.id if parent else False, "color": color},
            unique_domain=[("name", "=", name)],
        )

    def _ensure_public_category(self, suffix, name, parent=False):
        return self._upsert(
            "product.public.category",
            suffix,
            {"name": name, "parent_id": parent.id if parent else False},
            unique_domain=[("name", "=", name)],
        )

    def _ensure_product(self, suffix, values, unique_code):
        supported_fields = self.env["product.template"]._fields
        clean_values = {key: value for key, value in values.items() if key in supported_fields}
        product = self._upsert("product.template", suffix, clean_values, unique_domain=[("default_code", "=", unique_code)])
        return product

    def _assign_vendor(self, product_tmpl, partner, price, delay=2):
        supplier = self._upsert(
            "product.supplierinfo",
            f"supplierinfo_{product_tmpl.default_code}_{partner.id}",
            {
                "partner_id": partner.id,
                "product_tmpl_id": product_tmpl.id,
                "price": price,
                "delay": delay,
            },
            unique_domain=[("partner_id", "=", partner.id), ("product_tmpl_id", "=", product_tmpl.id)],
        )
        return supplier

    def _ensure_orderpoint(self, suffix, product, location, min_qty, max_qty):
        return self._upsert(
            "stock.warehouse.orderpoint",
            suffix,
            {
                "product_id": product.id,
                "location_id": location.id,
                "product_min_qty": min_qty,
                "product_max_qty": max_qty,
                "trigger": "auto",
            },
            unique_domain=[("product_id", "=", product.id), ("location_id", "=", location.id)],
        )

    def _update_stock(self, product, location, qty, lot=False):
        self.env["stock.quant"].sudo()._update_available_quantity(product, location, qty, lot_id=lot)

    def _ensure_lot(self, suffix, product, name, days_valid=7):
        lot_vals = {
            "name": name,
            "product_id": product.id,
            "company_id": self.env.company.id,
        }
        lot = self._upsert("stock.lot", suffix, lot_vals, unique_domain=[("name", "=", name), ("product_id", "=", product.id)])
        today = fields.Datetime.now()
        update = {}
        for field_name, delta in {
            "expiration_date": timedelta(days=days_valid),
            "use_date": timedelta(days=max(days_valid - 1, 1)),
            "removal_date": timedelta(days=max(days_valid - 2, 1)),
            "alert_date": timedelta(days=max(days_valid - 3, 1)),
        }.items():
            if field_name in lot._fields:
                update[field_name] = today + delta
        if update:
            lot.write(update)
        return lot

    def _ensure_catalog(self, company, partners):
        sale_tax = self.env["account.tax"].search([("type_tax_use", "=", "sale"), ("company_id", "=", company.id)], limit=1)
        purchase_tax = self.env["account.tax"].search([("type_tax_use", "=", "purchase"), ("company_id", "=", company.id)], limit=1)
        warehouse = self.env["stock.warehouse"].search([("company_id", "=", company.id)], limit=1)
        location = warehouse.lot_stock_id

        stock_root = self._ensure_product_category("categ_stock_root", "Catalogue Le Rendez Vous")
        categ_frais = self._ensure_product_category("categ_frais", "Frais", stock_root)
        categ_sec = self._ensure_product_category("categ_sec", "Sec", stock_root)
        categ_boissons = self._ensure_product_category("categ_boissons", "Boissons", stock_root)
        categ_emballages = self._ensure_product_category("categ_emballages", "Emballages", stock_root)
        categ_entretien = self._ensure_product_category("categ_entretien", "Entretien", stock_root)
        categ_restaurant = self._ensure_product_category("categ_restaurant", "Restaurant", stock_root)
        categ_b2b = self._ensure_product_category("categ_b2b", "Produits B2B", stock_root)
        categ_courses = self._ensure_product_category("categ_courses", "Cours de cuisine", stock_root)

        pos_entrees = self._ensure_pos_category("pos_entrees", "Entrées", color=3)
        pos_plats = self._ensure_pos_category("pos_plats", "Plats signatures", color=7)
        pos_accompagnements = self._ensure_pos_category("pos_accompagnements", "Accompagnements", color=1)
        pos_desserts = self._ensure_pos_category("pos_desserts", "Desserts", color=4)
        pos_boissons = self._ensure_pos_category("pos_boissons", "Boissons fraîches", color=9)
        pos_mocktails = self._ensure_pos_category("pos_mocktails", "Mocktails signature", color=6)
        pos_cafes = self._ensure_pos_category("pos_cafes", "Cafés et infusions", color=2)

        public_packaged = self._ensure_public_category("public_packaged", "Épicerie premium")
        public_courses = self._ensure_public_category("public_courses", "Cours de cuisine")

        products = {}

        ingredient_specs = [
            ("poisson_capitaine", "Poisson capitaine", "ING-POISSON", categ_frais, "kg", 6.2, True, partners["suppliers"]["ndar_mareye"], 3800),
            ("poulet_fermier", "Poulet fermier", "ING-POULET", categ_frais, "kg", 8.5, True, partners["suppliers"]["niayes_fraicheur"], 2800),
            ("boeuf_braise", "Bœuf braisé", "ING-BOEUF", categ_frais, "kg", 7.0, False, partners["suppliers"]["niayes_fraicheur"], 4200),
            ("riz_brise", "Riz brisé parfumé", "ING-RIZ", categ_sec, "kg", 70.0, False, partners["suppliers"]["riz_fleuve"], 950),
            ("oignon", "Oignon jaune", "ING-OIGNON", categ_frais, "kg", 30.0, False, partners["suppliers"]["niayes_fraicheur"], 700),
            ("carotte", "Carotte", "ING-CAROTTE", categ_frais, "kg", 20.0, False, partners["suppliers"]["niayes_fraicheur"], 900),
            ("manioc", "Manioc", "ING-MANIOC", categ_frais, "kg", 18.0, False, partners["suppliers"]["niayes_fraicheur"], 600),
            ("gombo", "Gombo frais", "ING-GOMBO", categ_frais, "kg", 12.0, False, partners["suppliers"]["niayes_fraicheur"], 1100),
            ("pate_arachide", "Pâte d'arachide", "ING-ARACHIDE", categ_sec, "kg", 16.0, False, partners["suppliers"]["teranga_epices"], 2500),
            ("lait_caille", "Lait caillé", "ING-LAIT", categ_frais, "L", 15.0, True, partners["suppliers"]["niayes_fraicheur"], 1500),
            ("millet_fin", "Millet fin", "ING-MILLET", categ_sec, "kg", 14.0, False, partners["suppliers"]["riz_fleuve"], 1200),
            ("hibiscus", "Fleur d'hibiscus", "ING-BISSAP", categ_boissons, "kg", 10.0, False, partners["suppliers"]["casamance_fruits"], 2200),
            ("gingembre_frais", "Gingembre frais", "ING-GINGEMBRE", categ_boissons, "kg", 10.0, False, partners["suppliers"]["casamance_fruits"], 1400),
            ("bouye_pulpe", "Pulpe de bouye", "ING-BOUYE", categ_boissons, "kg", 9.0, False, partners["suppliers"]["casamance_fruits"], 1800),
            ("ditakh", "Ditakh", "ING-DITAKH", categ_boissons, "kg", 7.0, False, partners["suppliers"]["casamance_fruits"], 2400),
            ("menthe", "Menthe fraîche", "ING-MENTHE", categ_frais, "kg", 4.0, False, partners["suppliers"]["niayes_fraicheur"], 2000),
            ("cafe_touba_mix", "Café Touba mix", "ING-TOUBA", categ_boissons, "kg", 6.0, False, partners["suppliers"]["teranga_epices"], 3500),
            ("citron_vert", "Citron vert", "ING-CITRON", categ_frais, "kg", 16.0, False, partners["suppliers"]["casamance_fruits"], 1300),
            ("tamarin_pulpe", "Pulpe de tamarin", "ING-TAMARIN", categ_boissons, "kg", 9.0, False, partners["suppliers"]["casamance_fruits"], 1900),
            ("banane_plantain", "Banane plantain", "ING-PLANTAIN", categ_frais, "kg", 24.0, False, partners["suppliers"]["niayes_fraicheur"], 900),
            ("farine_ble", "Farine de blé", "ING-FARINE", categ_sec, "kg", 20.0, False, partners["suppliers"]["riz_fleuve"], 850),
            ("piment_doux", "Piment doux", "ING-PIMENT", categ_frais, "kg", 8.0, False, partners["suppliers"]["niayes_fraicheur"], 1600),
            ("cannelle", "Cannelle moulue", "ING-CANNELLE", categ_sec, "kg", 4.0, False, partners["suppliers"]["teranga_epices"], 4200),
            ("vanille", "Vanille naturelle", "ING-VANILLE", categ_sec, "kg", 2.0, False, partners["suppliers"]["teranga_epices"], 7800),
            ("huile", "Huile végétale", "ING-HUILE", categ_sec, "L", 18.0, False, partners["suppliers"]["teranga_epices"], 1300),
            ("tomate", "Tomate concentrée", "ING-TOMATE", categ_sec, "kg", 11.0, False, partners["suppliers"]["teranga_epices"], 1600),
        ]

        uom_kg = self._uom_ref("uom.product_uom_kgm", "kg")
        uom_l = self._uom_ref("uom.product_uom_litre", "L")
        uom_unit = self._uom_ref("uom.product_uom_unit", "Units")

        for key, name, code, categ, unit_code, qty, tracked, supplier, cost in ingredient_specs:
            uom = {"kg": uom_kg, "L": uom_l}.get(unit_code, uom_unit)
            product_vals = {
                "name": name,
                "default_code": code,
                "type": "consu",
                "is_storable": True,
                "categ_id": categ.id,
                "sale_ok": False,
                "purchase_ok": True,
                "available_in_pos": False,
                "uom_id": uom.id,
                "uom_po_id": uom.id,
                "tracking": "lot" if tracked else "none",
                "standard_price": cost,
                "image_1920": self._image_b64("ingredient.svg"),
                "taxes_id": [Command.set(sale_tax.ids)],
                "supplier_taxes_id": [Command.set(purchase_tax.ids)],
            }
            if tracked and "use_expiration_date" in self.env["product.template"]._fields:
                product_vals.update(
                    {
                        "use_expiration_date": True,
                        "expiration_time": 5,
                        "use_time": 4,
                        "removal_time": 3,
                        "alert_time": 2,
                    }
                )
            tmpl = self._ensure_product(
                f"product_{key}",
                product_vals,
                code,
            )
            products[key] = tmpl.product_variant_id
            self._assign_vendor(tmpl, supplier, cost)
            if tracked:
                lot = self._ensure_lot(f"lot_{key}_a", tmpl.product_variant_id, f"{code}-LOT-A", days_valid=5)
                self._update_stock(tmpl.product_variant_id, location, qty, lot=lot)
            else:
                self._update_stock(tmpl.product_variant_id, location, qty)

        packaging_specs = [
            ("barquette_premium", "Barquette premium", "PACK-BARQ", categ_emballages, 500, partners["suppliers"]["dakar_emballages"], 120),
            ("gobelet_compostable", "Gobelet compostable 50cl", "PACK-GOB", categ_emballages, 600, partners["suppliers"]["dakar_emballages"], 65),
            ("carton_kraft", "Carton livraison kraft", "PACK-KRAFT", categ_emballages, 400, partners["suppliers"]["dakar_emballages"], 180),
            ("detergent_cuisine", "Détergent cuisine pro", "HYG-DETER", categ_entretien, 80, partners["suppliers"]["baobab_hygiene"], 900),
        ]
        for key, name, code, categ, qty, supplier, cost in packaging_specs:
            tmpl = self._ensure_product(
                f"product_{key}",
                {
                    "name": name,
                    "default_code": code,
                    "type": "consu",
                    "is_storable": True,
                    "categ_id": categ.id,
                    "sale_ok": False,
                    "purchase_ok": True,
                    "uom_id": uom_unit.id,
                    "uom_po_id": uom_unit.id,
                    "standard_price": cost,
                    "image_1920": self._image_b64("packaging.svg"),
                    "taxes_id": [Command.set(sale_tax.ids)],
                    "supplier_taxes_id": [Command.set(purchase_tax.ids)],
                },
                code,
            )
            products[key] = tmpl.product_variant_id
            self._assign_vendor(tmpl, supplier, cost)
            self._update_stock(tmpl.product_variant_id, location, qty)

        restaurant_specs = [
            ("pastels_poisson", "Pastels de poisson", "POS-PASTELS", pos_entrees, categ_restaurant, 2800),
            ("brochettes_boeuf", "Brochettes de bœuf", "POS-BROCH", pos_entrees, categ_restaurant, 3900),
            ("thieboudienne_rouge", "Thiéboudienne rouge", "POS-THIEB", pos_plats, categ_restaurant, 6500),
            ("yassa_poulet", "Yassa poulet", "POS-YASSA", pos_plats, categ_restaurant, 5200),
            ("mafe_boeuf", "Mafé boeuf", "POS-MAFE", pos_plats, categ_restaurant, 5600),
            ("soupou_kandja", "Soupou kandja", "POS-KANDJA", pos_plats, categ_restaurant, 5900),
            ("domoda", "Domoda", "POS-DOMODA", pos_plats, categ_restaurant, 5400),
            ("poisson_braise_citron", "Poisson braisé citron", "POS-PBR", pos_plats, categ_restaurant, 6100),
            ("poulet_braise", "Poulet braisé", "POS-PBRAISE", pos_plats, categ_restaurant, 4800),
            ("riz_parfume", "Riz parfumé", "POS-RIZPAR", pos_accompagnements, categ_restaurant, 1800),
            ("plantain_roti", "Plantain rôti", "POS-PLANTAIN", pos_accompagnements, categ_restaurant, 1900),
            ("thiakry", "Thiakry", "POS-THIAK", pos_desserts, categ_restaurant, 2200),
            ("degue", "Dégué", "POS-DEGUE", pos_desserts, categ_restaurant, 2300),
            ("creme_bouye", "Crème bouye", "POS-CBOUYE", pos_desserts, categ_restaurant, 2500),
        ]
        for key, name, code, pos_categ, categ, price in restaurant_specs:
            tmpl = self._ensure_product(
                f"product_{key}",
                {
                    "name": name,
                    "default_code": code,
                    "type": "consu",
                    "categ_id": categ.id,
                    "sale_ok": True,
                    "purchase_ok": False,
                    "available_in_pos": True,
                    "uom_id": uom_unit.id,
                    "uom_po_id": uom_unit.id,
                    "list_price": price,
                    "standard_price": round(price * 0.4, 2),
                    "pos_categ_ids": [Command.set([pos_categ.id])],
                    "taxes_id": [Command.set(sale_tax.ids)],
                    "image_1920": self._image_b64("restaurant_dish.svg"),
                    "public_description": f"<p>{name} préparé dans l'esprit maison Le Rendez Vous.</p>",
                },
                code,
            )
            products[key] = tmpl.product_variant_id

        drink_specs = [
            ("bissap", "Bissap", "BAR-BISSAP", pos_boissons, 1800),
            ("gingembre", "Gingembre", "BAR-GING", pos_boissons, 1900),
            ("bouye", "Bouye", "BAR-BOUYE", pos_boissons, 2000),
            ("ditakh", "Ditakh", "BAR-DITAKH", pos_boissons, 2100),
            ("jus_tamarin", "Jus de tamarin", "BAR-TAMARIN", pos_boissons, 2200),
            ("citronnade_menthe", "Citronnade menthe", "BAR-CITRON", pos_mocktails, 2200),
            ("citron_gingembre_tonic", "Citron gingembre tonic", "BAR-CGT", pos_mocktails, 2400),
            ("bouye_vanille", "Bouye vanille", "BAR-BVAN", pos_mocktails, 2500),
            ("cafe_touba", "Café Touba", "BAR-TOUBA", pos_cafes, 1500),
            ("infusion_menthe_cannelle", "Infusion menthe cannelle", "BAR-INFUSION", pos_cafes, 1700),
            ("teranga_sunrise", "Teranga Sunrise", "BAR-SUN", pos_mocktails, 2600),
            ("dakar_breeze", "Dakar Breeze", "BAR-BREEZE", pos_mocktails, 2700),
        ]
        for key, name, code, pos_categ, price in drink_specs:
            tmpl = self._ensure_product(
                f"product_{key}",
                {
                    "name": name,
                    "default_code": code,
                    "type": "consu",
                    "categ_id": categ_boissons.id,
                    "sale_ok": True,
                    "purchase_ok": False,
                    "available_in_pos": True,
                    "uom_id": uom_unit.id,
                    "uom_po_id": uom_unit.id,
                    "list_price": price,
                    "standard_price": round(price * 0.35, 2),
                    "pos_categ_ids": [Command.set([pos_categ.id])],
                    "taxes_id": [Command.set(sale_tax.ids)],
                    "image_1920": self._image_b64("drink_signature.svg"),
                    "public_description": f"<p>{name} sans alcool, préparé pour le bar signature Le Rendez Vous.</p>",
                },
                code,
            )
            products[key] = tmpl.product_variant_id

        packaged_specs = [
            ("base_bissap_5l", "Base de bissap 5L", "B2B-BISSAP5", 18500, True),
            ("concentre_gingembre_5l", "Concentré de gingembre 5L", "B2B-GING5", 21500, True),
            ("marinade_yassa_2kg", "Marinade Yassa 2kg", "B2B-YASSA2", 9800, True),
            ("base_sauce_mafe_2kg", "Base sauce mafé 2kg", "B2B-MAFE2", 11200, True),
            ("mix_epices_thieb_1kg", "Mix épices thiéboudienne 1kg", "B2B-EPI1", 12400, True),
            ("bissap_premium_1l", "Bissap premium 1L", "WEB-BISSAP1", 3200, True),
            ("sirop_bissap_75cl", "Sirop de bissap 75cl", "WEB-SIROPB", 5400, True),
            ("sauce_yassa_500g", "Sauce Yassa 500g", "B2B-YASSA500", 4200, True),
            ("fond_thieb_1l", "Fond thiéboudienne 1L", "B2B-FONDTH", 4600, True),
            ("concentre_bouye_3l", "Concentré de bouye 3L", "B2B-BOUYE3", 14900, True),
        ]
        for key, name, code, price, website in packaged_specs:
            tmpl = self._ensure_product(
                f"product_{key}",
                {
                    "name": name,
                    "default_code": code,
                    "type": "consu",
                    "is_storable": True,
                    "categ_id": categ_b2b.id,
                    "sale_ok": True,
                    "purchase_ok": False,
                    "uom_id": uom_unit.id,
                    "uom_po_id": uom_unit.id,
                    "list_price": price,
                    "standard_price": round(price * 0.45, 2),
                    "taxes_id": [Command.set(sale_tax.ids)],
                    "website_published": website,
                    "public_categ_ids": [Command.set([public_packaged.id])] if website else False,
                    "image_1920": self._image_b64("packaging.svg"),
                    "website_description": f"<p>{name} pour la distribution premium B2B et B2C.</p>",
                },
                code,
            )
            products[key] = tmpl.product_variant_id
            self._update_stock(tmpl.product_variant_id, location, 80)

        # Recipes for kitchen stock control and bar
        self._ensure_bom(
            "bom_pastels_poisson",
            products["pastels_poisson"],
            [
                (products["poisson_capitaine"], 0.18),
                (products["farine_ble"], 0.12),
                (products["huile"], 0.03),
                (products["oignon"], 0.05),
            ],
        )
        self._ensure_bom(
            "bom_brochettes_boeuf",
            products["brochettes_boeuf"],
            [
                (products["boeuf_braise"], 0.35),
                (products["oignon"], 0.06),
                (products["piment_doux"], 0.04),
                (products["huile"], 0.02),
            ],
        )
        self._ensure_bom(
            "bom_thieboudienne_rouge",
            products["thieboudienne_rouge"],
            [
                (products["poisson_capitaine"], 1.10),
                (products["riz_brise"], 1.65),
                (products["carotte"], 0.18),
                (products["manioc"], 0.15),
                (products["huile"], 0.08),
                (products["tomate"], 0.12),
            ],
        )
        self._ensure_bom(
            "bom_yassa_poulet",
            products["yassa_poulet"],
            [
                (products["poulet_fermier"], 0.95),
                (products["oignon"], 0.22),
                (products["huile"], 0.04),
                (products["riz_brise"], 0.30),
            ],
        )
        self._ensure_bom(
            "bom_mafe_boeuf",
            products["mafe_boeuf"],
            [
                (products["boeuf_braise"], 0.90),
                (products["pate_arachide"], 0.18),
                (products["riz_brise"], 0.28),
                (products["huile"], 0.05),
                (products["tomate"], 0.10),
            ],
        )
        self._ensure_bom(
            "bom_soupou_kandja",
            products["soupou_kandja"],
            [
                (products["boeuf_braise"], 0.60),
                (products["gombo"], 0.25),
                (products["huile"], 0.04),
                (products["riz_brise"], 0.25),
            ],
        )
        self._ensure_bom(
            "bom_domoda",
            products["domoda"],
            [
                (products["boeuf_braise"], 0.75),
                (products["pate_arachide"], 0.10),
                (products["tomate"], 0.08),
                (products["riz_brise"], 0.28),
            ],
        )
        self._ensure_bom(
            "bom_poisson_braise_citron",
            products["poisson_braise_citron"],
            [
                (products["poisson_capitaine"], 0.80),
                (products["citron_vert"], 0.08),
                (products["oignon"], 0.12),
                (products["huile"], 0.04),
            ],
        )
        self._ensure_bom(
            "bom_poulet_braise",
            products["poulet_braise"],
            [
                (products["poulet_fermier"], 0.85),
                (products["oignon"], 0.14),
                (products["piment_doux"], 0.05),
                (products["huile"], 0.04),
            ],
        )
        self._ensure_bom(
            "bom_plantain_roti",
            products["plantain_roti"],
            [
                (products["banane_plantain"], 0.35),
                (products["huile"], 0.02),
            ],
        )
        self._ensure_bom(
            "bom_thiakry",
            products["thiakry"],
            [
                (products["millet_fin"], 0.12),
                (products["lait_caille"], 0.25),
            ],
        )
        self._ensure_bom(
            "bom_degue",
            products["degue"],
            [
                (products["millet_fin"], 0.10),
                (products["lait_caille"], 0.22),
            ],
        )
        self._ensure_bom(
            "bom_creme_bouye",
            products["creme_bouye"],
            [
                (products["bouye_pulpe"], 0.10),
                (products["lait_caille"], 0.18),
                (products["vanille"], 0.005),
            ],
        )
        self._ensure_bom(
            "bom_bissap",
            products["bissap"],
            [
                (products["hibiscus"], 0.05),
                (products["carton_kraft"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_gingembre",
            products["gingembre"],
            [
                (products["gingembre_frais"], 0.08),
                (products["gobelet_compostable"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_bouye",
            products["bouye"],
            [
                (products["bouye_pulpe"], 0.10),
                (products["gobelet_compostable"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_jus_tamarin",
            products["jus_tamarin"],
            [
                (products["tamarin_pulpe"], 0.08),
                (products["gobelet_compostable"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_teranga_sunrise",
            products["teranga_sunrise"],
            [
                (products["hibiscus"], 0.03),
                (products["gingembre_frais"], 0.02),
                (products["menthe"], 0.01),
                (products["gobelet_compostable"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_dakar_breeze",
            products["dakar_breeze"],
            [
                (products["bouye_pulpe"], 0.04),
                (products["ditakh"], 0.03),
                (products["menthe"], 0.01),
                (products["gobelet_compostable"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_citron_gingembre_tonic",
            products["citron_gingembre_tonic"],
            [
                (products["citron_vert"], 0.05),
                (products["gingembre_frais"], 0.04),
                (products["menthe"], 0.01),
                (products["gobelet_compostable"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_bouye_vanille",
            products["bouye_vanille"],
            [
                (products["bouye_pulpe"], 0.09),
                (products["lait_caille"], 0.08),
                (products["vanille"], 0.004),
                (products["gobelet_compostable"], 1.0),
            ],
        )
        self._ensure_bom(
            "bom_infusion_menthe_cannelle",
            products["infusion_menthe_cannelle"],
            [
                (products["menthe"], 0.01),
                (products["cannelle"], 0.003),
                (products["cafe_touba_mix"], 0.01),
                (products["gobelet_compostable"], 1.0),
            ],
        )

        workcenter_mix = self._upsert("mrp.workcenter", "workcenter_mixologie", {"name": "Atelier mixologie premium", "company_id": company.id})
        workcenter_pack = self._upsert("mrp.workcenter", "workcenter_conditionnement", {"name": "Conditionnement premium", "company_id": company.id})

        self._ensure_manufacturing_bom(
            "bom_base_bissap_5l",
            products["base_bissap_5l"],
            [(products["hibiscus"], 1.8), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Infusion et macération", 40), (workcenter_pack, "Conditionnement 5L", 20)],
        )
        self._ensure_manufacturing_bom(
            "bom_concentre_gingembre_5l",
            products["concentre_gingembre_5l"],
            [(products["gingembre_frais"], 2.1), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Extraction gingembre", 35), (workcenter_pack, "Conditionnement 5L", 20)],
        )
        self._ensure_manufacturing_bom(
            "bom_marinade_yassa_2kg",
            products["marinade_yassa_2kg"],
            [(products["oignon"], 0.8), (products["huile"], 0.2), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Mélange marinade", 25), (workcenter_pack, "Conditionnement 2kg", 15)],
        )
        self._ensure_manufacturing_bom(
            "bom_base_sauce_mafe_2kg",
            products["base_sauce_mafe_2kg"],
            [(products["pate_arachide"], 0.9), (products["tomate"], 0.4), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Mélange sauce mafé", 25), (workcenter_pack, "Conditionnement 2kg", 15)],
        )
        self._ensure_manufacturing_bom(
            "bom_mix_epices_1kg",
            products["mix_epices_thieb_1kg"],
            [(products["cafe_touba_mix"], 0.6), (products["tomate"], 0.1), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Assemblage d'épices", 18), (workcenter_pack, "Ensachage premium", 10)],
        )
        self._ensure_manufacturing_bom(
            "bom_sirop_bissap_75cl",
            products["sirop_bissap_75cl"],
            [(products["hibiscus"], 0.20), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Réduction du sirop", 28), (workcenter_pack, "Embouteillage 75cl", 12)],
        )
        self._ensure_manufacturing_bom(
            "bom_sauce_yassa_500g",
            products["sauce_yassa_500g"],
            [(products["oignon"], 0.30), (products["huile"], 0.08), (products["citron_vert"], 0.06), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Cuisson sauce yassa", 24), (workcenter_pack, "Conditionnement 500g", 10)],
        )
        self._ensure_manufacturing_bom(
            "bom_fond_thieb_1l",
            products["fond_thieb_1l"],
            [(products["tomate"], 0.25), (products["huile"], 0.05), (products["cafe_touba_mix"], 0.02), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Préparation fond signature", 22), (workcenter_pack, "Mise en bouteille 1L", 10)],
        )
        self._ensure_manufacturing_bom(
            "bom_concentre_bouye_3l",
            products["concentre_bouye_3l"],
            [(products["bouye_pulpe"], 0.85), (products["vanille"], 0.01), (products["carton_kraft"], 1.0)],
            [(workcenter_mix, "Concentration bouye", 26), (workcenter_pack, "Conditionnement 3L", 14)],
        )

        for manufactured_key in [
            "base_bissap_5l",
            "concentre_gingembre_5l",
            "marinade_yassa_2kg",
            "base_sauce_mafe_2kg",
            "mix_epices_thieb_1kg",
            "sirop_bissap_75cl",
            "sauce_yassa_500g",
            "fond_thieb_1l",
            "concentre_bouye_3l",
        ]:
            product = products[manufactured_key]
            route_ids = []
            warehouse = self.env["stock.warehouse"].search([("company_id", "=", company.id)], limit=1)
            if warehouse.mto_pull_id and warehouse.mto_pull_id.route_id:
                route_ids.append(Command.link(warehouse.mto_pull_id.route_id.id))
            if getattr(warehouse, "manufacture_pull_id", False) and warehouse.manufacture_pull_id.route_id:
                route_ids.append(Command.link(warehouse.manufacture_pull_id.route_id.id))
            product.product_tmpl_id.write({"route_ids": route_ids})
            self._ensure_orderpoint(f"orderpoint_{manufactured_key}", product, location, 8, 20)

        for key in ["poisson_capitaine", "poulet_fermier", "riz_brise", "hibiscus", "gingembre_frais", "barquette_premium", "citron_vert", "banane_plantain", "tamarin_pulpe"]:
            self._ensure_orderpoint(f"orderpoint_{key}", products[key], location, 5, 25)

        return {
            "warehouse": warehouse,
            "location": location,
            "products": products,
            "pos_categories": {
                "entrees": pos_entrees,
                "plats": pos_plats,
                "accompagnements": pos_accompagnements,
                "desserts": pos_desserts,
                "boissons": pos_boissons,
                "mocktails": pos_mocktails,
                "cafes": pos_cafes,
            },
            "public_categories": {"packaged": public_packaged, "courses": public_courses},
        }

    def _ensure_bom(self, suffix, product, components):
        bom = self._upsert(
            "mrp.bom",
            suffix,
            {
                "product_tmpl_id": product.product_tmpl_id.id,
                "product_id": product.id,
                "product_qty": 1.0,
                "product_uom_id": product.uom_id.id,
                "type": "normal",
            },
            unique_domain=[("product_id", "=", product.id)],
        )
        for index, (component, qty) in enumerate(components, start=1):
            self._upsert(
                "mrp.bom.line",
                f"{suffix}_line_{index}",
                {
                    "bom_id": bom.id,
                    "product_id": component.id,
                    "product_qty": qty,
                    "product_uom_id": component.uom_id.id,
                },
                unique_domain=[("bom_id", "=", bom.id), ("product_id", "=", component.id)],
            )
        return bom

    def _ensure_manufacturing_bom(self, suffix, product, components, operations):
        bom = self._ensure_bom(suffix, product, components)
        for index, (workcenter, name, minutes) in enumerate(operations, start=1):
            self._upsert(
                "mrp.routing.workcenter",
                f"{suffix}_op_{index}",
                {
                    "bom_id": bom.id,
                    "name": name,
                    "workcenter_id": workcenter.id,
                    "time_mode": "manual",
                    "time_cycle_manual": minutes,
                    "sequence": index * 10,
                },
                unique_domain=[("bom_id", "=", bom.id), ("name", "=", name)],
            )
        return bom

    # -------------------------------------------------------------------------
    # POS / kitchen
    # -------------------------------------------------------------------------

    def _ensure_pos_setup(self, company, journals, users, catalog):
        receivable = self.env["account.account"].search([("account_type", "=", "asset_receivable"), ("company_ids", "in", company.id)], limit=1)
        pm_cash_restaurant = self._ensure_payment_method(company, "pm_cash_restaurant", "Espèces Restaurant", journal=journals["cash_restaurant"], receivable=receivable, is_cash=True)
        pm_cash_bar = self._ensure_payment_method(company, "pm_cash_bar", "Espèces Bar", journal=journals["cash_bar"], receivable=receivable, is_cash=True)
        pm_card = self._ensure_payment_method(company, "pm_card", "Carte", journal=journals["bank_teranga"], receivable=receivable)
        pm_wave = self._ensure_payment_method(company, "pm_wave", "Wave", journal=journals["wave"], receivable=receivable)
        pm_orange = self._ensure_payment_method(company, "pm_orange", "Orange Money", journal=journals["orange"], receivable=receivable)
        pm_b2b = self._ensure_payment_method(company, "pm_b2b", "Paiement différé B2B", journal=False, receivable=receivable)

        warehouse = catalog["warehouse"]
        sale_journal = self.env["account.journal"].search([("type", "in", ("sale", "general")), ("company_id", "=", company.id)], limit=1)
        invoice_journal = self.env["account.journal"].search([("type", "=", "sale"), ("company_id", "=", company.id)], limit=1)
        default_screen = self._pos_default_screen_value()

        restaurant_pos = self._upsert(
            "pos.config",
            "pos_restaurant_salle",
            {
                "name": "Restaurant Salle",
                "company_id": company.id,
                "journal_id": sale_journal.id,
                "invoice_journal_id": invoice_journal.id,
                "warehouse_id": warehouse.id,
                "picking_type_id": warehouse.pos_type_id.id,
                "payment_method_ids": [Command.set([pm_cash_restaurant.id, pm_card.id, pm_wave.id, pm_orange.id, pm_b2b.id])],
                "module_pos_restaurant": True,
                "module_pos_hr": True,
                "use_pricelist": True,
                "iface_splitbill": True,
                "iface_printbill": True,
                "default_screen": default_screen,
                "kitchen_stock_workflow_enabled": True,
                "kitchen_stock_policy": "warn",
                "kitchen_stock_low_qty_threshold": 5.0,
                "kitchen_replenishment_enabled": True,
                "kitchen_replenishment_user_id": users["users"]["ousmane_fall"].id,
                "kitchen_waiter_notifications_enabled": True,
                "kitchen_waiter_tracking_enabled": True,
                "kitchen_waiter_force_assignment_on_submit": True,
                "receipt_header": "Le Rendez Vous - Démonstration premium",
                "receipt_footer": "Merci pour votre visite. Teranga et excellence au rendez-vous.",
            },
            unique_domain=[("name", "=", "Restaurant Salle"), ("company_id", "=", company.id)],
        )

        bar_pos = self._upsert(
            "pos.config",
            "pos_bar_signature",
            {
                "name": "Bar Signature",
                "company_id": company.id,
                "journal_id": sale_journal.id,
                "invoice_journal_id": invoice_journal.id,
                "warehouse_id": warehouse.id,
                "picking_type_id": warehouse.pos_type_id.id,
                "payment_method_ids": [Command.set([pm_cash_bar.id, pm_card.id, pm_wave.id, pm_orange.id])],
                "module_pos_restaurant": True,
                "module_pos_hr": True,
                "use_pricelist": True,
                "default_screen": default_screen,
                "receipt_header": "Bar Signature - Démonstration",
                "receipt_footer": "Boissons premium sans alcool",
            },
            unique_domain=[("name", "=", "Bar Signature"), ("company_id", "=", company.id)],
        )

        restaurant_employees = [users["employees"][key].id for key in ["mame_diarra_fall", "ibrahima_sarr", "amy_ndao", "cheikh_seck", "coumba_gueye"]]
        bar_employees = [users["employees"][key].id for key in ["marieme_sy", "pape_moussa_ndiaye", "sokhna_kane"]]

        restaurant_pos.write(
            {
                "advanced_employee_ids": [Command.set([users["employees"]["mame_diarra_fall"].id])],
                "basic_employee_ids": [Command.set([users["employees"]["ibrahima_sarr"].id, users["employees"]["amy_ndao"].id, users["employees"]["cheikh_seck"].id])],
                "minimal_employee_ids": [Command.set([users["employees"]["coumba_gueye"].id])],
            }
        )
        bar_pos.write(
            {
                "advanced_employee_ids": [Command.set([users["employees"]["marieme_sy"].id])],
                "basic_employee_ids": [Command.set([users["employees"]["pape_moussa_ndiaye"].id])],
                "minimal_employee_ids": [Command.set([users["employees"]["sokhna_kane"].id])],
            }
        )
        self._disable_delivery_dispatch(restaurant_pos, users)
        self._disable_delivery_dispatch(bar_pos, users)

        salle_interieure = self._ensure_floor("floor_main_floor", "Salle intérieure", restaurant_pos, "floor_main_floor.png")
        salon_prive = self._ensure_floor("floor_salon_vip", "Salon privé", restaurant_pos, "floor_salon_vip.png")
        salon_boissons = self._ensure_floor("floor_lounge_bar", "Salon boissons", bar_pos, "floor_lounge_bar.png")

        self._ensure_table(salle_interieure, "main_floor_t1", 1, 8, 126, 625, 260, 150, ["mame_diarra_fall", "ibrahima_sarr"], color="rgb(235,109,109)")
        self._ensure_table(salle_interieure, "main_floor_t2", 2, 4, 472, 344, 140, 140, ["ibrahima_sarr"], color="rgb(53,211,116)")
        self._ensure_table(salle_interieure, "main_floor_t3", 3, 4, 762, 344, 140, 140, ["amy_ndao"], color="rgb(53,211,116)")
        self._ensure_table(salle_interieure, "main_floor_t4", 4, 4, 1144, 190, 145, 145, ["cheikh_seck"], color="rgb(172,109,173)")
        self._ensure_table(salon_prive, "vip_t7", 7, 8, 597, 188, 245, 110, ["mame_diarra_fall", "ibrahima_sarr"], color="rgb(235,109,109)")
        self._ensure_table(salon_prive, "vip_t8", 8, 8, 597, 671, 245, 110, ["mame_diarra_fall", "amy_ndao"], color="rgb(235,109,109)")
        self._ensure_table(salon_boissons, "bar_t9", 9, 2, 679, 331, 110, 80, ["pape_moussa_ndiaye"], color="rgb(172,109,173)")
        self._ensure_table(salon_boissons, "bar_t10", 10, 4, 457, 533, 125, 125, ["sokhna_kane"], color="rgb(53,211,116)")
        self._ensure_table(salon_boissons, "bar_t11", 11, 2, 767, 658, 100, 72, ["pape_moussa_ndiaye"], color="rgb(53,211,116)")
        self._ensure_table(salon_boissons, "bar_t12", 12, 6, 1095, 307, 182, 130, ["marieme_sy", "pape_moussa_ndiaye"], color="rgb(235,109,109)")
        self._ensure_table(salon_boissons, "bar_t13", 13, 6, 1076, 618, 188, 136, ["marieme_sy", "sokhna_kane"], color="rgb(235,109,109)")
        self._cleanup_extra_demo_floors([restaurant_pos, bar_pos], [salle_interieure.id, salon_prive.id, salon_boissons.id])
        self._cleanup_extra_demo_tables(salle_interieure, [1, 2, 3, 4])
        self._cleanup_extra_demo_tables(salon_prive, [7, 8])
        self._cleanup_extra_demo_tables(salon_boissons, [9, 10, 11, 12, 13])

        hot_display = self._upsert(
            "pos.prep.display",
            "prep_display_cuisine_chaude",
            {
                "name": "Cuisine chaude",
                "company_id": company.id,
                "pos_config_ids": [Command.set([restaurant_pos.id])],
                "category_ids": [Command.set([catalog["pos_categories"]["plats"].id, catalog["pos_categories"]["accompagnements"].id])],
                # Le module stock cuisine exige qu'une étape de point de contrôle
                # soit déjà définie dès que le flux est activé.
                # On crée donc d'abord l'écran sans activation, puis on le
                # configure juste après quand les étapes par défaut existent.
                "kitchen_stock_control_enabled": False,
                "kitchen_stock_trigger": "stage",
            },
            unique_domain=[("name", "=", "Cuisine chaude"), ("company_id", "=", company.id)],
        )
        drink_display = self._upsert(
            "pos.prep.display",
            "prep_display_boissons_desserts",
            {
                "name": "Boissons & desserts",
                "company_id": company.id,
                "pos_config_ids": [Command.set([restaurant_pos.id, bar_pos.id])],
                "category_ids": [Command.set([catalog["pos_categories"]["desserts"].id, catalog["pos_categories"]["boissons"].id, catalog["pos_categories"]["mocktails"].id, catalog["pos_categories"]["cafes"].id])],
                "kitchen_stock_control_enabled": False,
                "kitchen_stock_trigger": "stage",
            },
            unique_domain=[("name", "=", "Boissons & desserts"), ("company_id", "=", company.id)],
        )

        self._configure_prep_display_stages(hot_display)
        self._configure_prep_display_stages(drink_display)

        return {
            "restaurant_pos": restaurant_pos,
            "bar_pos": bar_pos,
            "payment_methods": {
                "cash_restaurant": pm_cash_restaurant,
                "cash_bar": pm_cash_bar,
                "card": pm_card,
                "wave": pm_wave,
                "orange": pm_orange,
                "b2b": pm_b2b,
            },
            "floors": {
                "salle_interieure": salle_interieure,
                "salon_prive": salon_prive,
                "salon_boissons": salon_boissons,
            },
            "prep_displays": {
                "hot": hot_display,
                "drinks": drink_display,
            },
        }

    def _ensure_floor(self, suffix, name, config, background_filename):
        floor = self._upsert(
            "restaurant.floor",
            suffix,
            {
                "name": name,
                "pos_config_ids": [Command.set([config.id])],
                "background_color": "white",
                "floor_background_image": self._image_b64(background_filename),
            },
            unique_domain=[("name", "=", name)],
        )
        return floor

    def _ensure_table(self, floor, suffix, number, seats, pos_h, pos_v, width, height, waiter_keys, color="rgb(53,211,116)"):
        waiter_ids = [self._ref(f"user_{key}").id for key in waiter_keys if self._ref(f"user_{key}")]
        self._upsert(
            "restaurant.table",
            suffix,
            {
                "floor_id": floor.id,
                "table_number": number,
                "seats": seats,
                "shape": "square",
                "position_h": pos_h,
                "position_v": pos_v,
                "width": width,
                "height": height,
                "color": color,
                "service_waiter_user_ids": [Command.set(waiter_ids)],
            },
            unique_domain=[("floor_id", "=", floor.id), ("table_number", "=", number)],
        )

    def _configure_prep_display_stages(self, display):
        ordered = display.stage_ids.sorted(key=lambda stage: (stage.sequence, stage.id))
        if len(ordered) >= 2:
            display.write(
                {
                    "kitchen_stock_control_enabled": True,
                    "kitchen_stock_trigger": "stage",
                    "kitchen_stock_checkpoint_stage_id": ordered[0].id,
                    "waiter_notification_stage_id": ordered[1].id,
                }
            )
        else:
            display.write(
                {
                    "kitchen_stock_control_enabled": False,
                    "kitchen_stock_checkpoint_stage_id": False,
                    "waiter_notification_stage_id": False,
                }
            )

    def _cleanup_extra_demo_floors(self, pos_configs, keep_floor_ids):
        config_ids = [config.id for config in pos_configs]
        floor_model = self.env["restaurant.floor"].sudo()
        floors = floor_model.search(
            [
                ("id", "not in", keep_floor_ids),
                "|",
                ("pos_config_ids", "in", config_ids),
                ("name", "in", ["Le Rendez Vous", "Restaurant Salle", "Bar Signature", "Bar Halal Lounge", "Main Floor", "Patio", "Salon VIP", "Lounge Bar"]),
            ]
        )
        if floors:
            floors.unlink()

    def _cleanup_extra_demo_tables(self, floor, keep_numbers):
        tables = self.env["restaurant.table"].sudo().search(
            [("floor_id", "=", floor.id), ("table_number", "not in", keep_numbers)]
        )
        if tables:
            tables.unlink()

    def _finalize_demo_layout(self, pos_data):
        self._cleanup_extra_demo_floors(
            [pos_data["restaurant_pos"], pos_data["bar_pos"]],
            [
                pos_data["floors"]["salle_interieure"].id,
                pos_data["floors"]["salon_prive"].id,
                pos_data["floors"]["salon_boissons"].id,
            ],
        )
        self._cleanup_extra_demo_tables(pos_data["floors"]["salle_interieure"], [1, 2, 3, 4])
        self._cleanup_extra_demo_tables(pos_data["floors"]["salon_prive"], [7, 8])
        self._cleanup_extra_demo_tables(pos_data["floors"]["salon_boissons"], [9, 10, 11, 12, 13])

    def _disable_delivery_dispatch(self, pos_config, users):
        if "delivery_dispatch_enabled" not in pos_config._fields:
            return
        values = {
            "delivery_dispatch_enabled": False,
            "delivery_auto_assign_enabled": False,
            "delivery_tracking_enabled": False,
            "delivery_mobile_api_enabled": False,
            "delivery_require_customer_geo": False,
        }
        if "delivery_dispatch_user_id" in pos_config._fields:
            values["delivery_dispatch_user_id"] = users["users"]["awa_diop"].id
        if "delivery_rider_ids" in pos_config._fields:
            values["delivery_rider_ids"] = [Command.clear()]
        pos_config.write(values)

    def _ensure_replenishment_demo(self, pos_data, users, catalog):
        self._upsert(
            "pos.kitchen.replenishment",
            "replenishment_poisson_rupture",
            {
                "pos_config_id": pos_data["restaurant_pos"].id,
                "product_id": catalog["products"]["poisson_capitaine"].id,
                "prep_display_id": pos_data["prep_displays"]["hot"].id,
                "assigned_user_id": users["users"]["ousmane_fall"].id,
                "state": "open",
                "severity": "danger",
                "required_qty": 12.0,
                "available_qty": 3.0,
                "shortage_qty": 9.0,
                "threshold_qty": 5.0,
                "note": "Rupture démonstration poisson pour le service du midi.",
            },
        )

    # -------------------------------------------------------------------------
    # B2B / website / courses / knowledge
    # -------------------------------------------------------------------------

    def _ensure_sale_order(self, suffix, partner, user, lines, origin=False, website=False, payment_term=False):
        order = self._upsert(
            "sale.order",
            suffix,
            {
                "partner_id": partner.id,
                "partner_invoice_id": partner.id,
                "partner_shipping_id": partner.id,
                "user_id": user.id,
                "origin": origin or "",
                "website_id": website.id if website else False,
                "payment_term_id": payment_term.id if payment_term else False,
            },
            unique_domain=[("client_order_ref", "=", suffix)],
        )
        order.client_order_ref = suffix
        order.order_line.unlink()
        for line in lines:
            self.env["sale.order.line"].sudo().create(
                {
                    "order_id": order.id,
                    "product_id": line["product"].id,
                    "name": line.get("name") or line["product"].display_name,
                    "product_uom_qty": line["qty"],
                    "price_unit": line.get("price") or line["product"].lst_price,
                    "event_id": line.get("event_id", False),
                    "event_ticket_id": line.get("event_ticket_id", False),
                }
            )
        return order

    def _ensure_b2b_demo(self, company, users, partners, catalog):
        website = self.env["website"].search([("company_id", "=", company.id)], limit=1)
        payterm = self.env["account.payment.term"].search([("company_id", "=", company.id)], limit=1)

        quote = self._ensure_sale_order(
            "sale_order_hotel_teranga",
            partners["customers"]["hotel_teranga_palace"],
            users["users"]["serigne_dia"],
            [
                {"product": catalog["products"]["base_bissap_5l"], "qty": 24},
                {"product": catalog["products"]["mix_epices_thieb_1kg"], "qty": 10},
            ],
            origin="Démo B2B - Hôtellerie premium",
            payment_term=payterm,
        )

        confirmed = self._ensure_sale_order(
            "sale_order_ngor_horizon",
            partners["customers"]["ngor_horizon"],
            users["users"]["serigne_dia"],
            [
                {"product": catalog["products"]["concentre_gingembre_5l"], "qty": 18},
                {"product": catalog["products"]["marinade_yassa_2kg"], "qty": 12},
            ],
            origin="Démo B2B - Résidence & banqueting",
            payment_term=payterm,
        )
        if confirmed.state in {"draft", "sent"}:
            confirmed.action_confirm()
        invoice = confirmed._create_invoices()
        invoice.action_post()
        invoice.button_draft()

        web_order = self._ensure_sale_order(
            "sale_order_web_bissap",
            partners["portal_partners"]["sokhna_diallo"],
            users["users"]["coumba_gueye"],
            [
                {"product": catalog["products"]["bissap_premium_1l"], "qty": 3},
            ],
            origin="Site Web - Démo B2C",
            website=website,
        )
        if web_order.state in {"draft", "sent"}:
            web_order.action_confirm()

        return {
            "quotation": quote,
            "confirmed_order": confirmed,
            "invoice": invoice,
            "web_order": web_order,
        }

    def _ensure_course_product(self, suffix, name, price, public_category):
        uom_unit = self._uom_ref("uom.product_uom_unit", "Units")
        sale_tax = self.env["account.tax"].search([("type_tax_use", "=", "sale"), ("company_id", "=", self.env.company.id)], limit=1)
        product = self._ensure_product(
            suffix,
            {
                "name": name,
                "default_code": suffix.upper().replace("PRODUCT_", "COURSE-"),
                "type": "service",
                "service_tracking": "event",
                "sale_ok": True,
                "purchase_ok": False,
                "categ_id": self._ref("categ_courses").id,
                "uom_id": uom_unit.id,
                "uom_po_id": uom_unit.id,
                "list_price": price,
                "image_1920": self._image_b64("course_banner.svg"),
                "website_published": True,
                "public_categ_ids": [Command.set([public_category.id])],
                "taxes_id": [Command.set(sale_tax.ids)],
            },
            suffix.upper().replace("PRODUCT_", "COURSE-"),
        )
        return product

    def _ensure_course_demo(self, company, users, partners):
        public_courses = self._ref("public_courses")
        venue = company.partner_id

        event_specs = [
            ("event_thieb_signature", "Atelier Thiéboudienne Signature", 85000, users["users"]["khady_sarr"], 16),
            ("event_mocktails", "Atelier Mocktails Signature", 65000, users["users"]["khady_sarr"], 20),
            ("event_brunch", "Brunch sénégalais de prestige", 92000, users["users"]["khady_sarr"], 18),
        ]
        events = {}
        tickets = {}
        for index, (key, name, price, responsible, seats) in enumerate(event_specs, start=1):
            date_begin = fields.Datetime.now() + timedelta(days=7 * index, hours=2)
            date_end = date_begin + timedelta(hours=3)
            event = self._upsert(
                "event.event",
                key,
                {
                    "name": name,
                    "company_id": company.id,
                    "event_type_id": False,
                    "user_id": responsible.id,
                    "organizer_id": company.partner_id.id,
                    "address_id": venue.id,
                    "date_begin": date_begin,
                    "date_end": date_end,
                    "seats_limited": True,
                    "seats_max": seats,
                    "description": f"<p>{name} animé par l'académie culinaire Le Rendez Vous.</p>",
                    "lang": "fr_FR",
                    "ticket_instructions": "<p>Présentez-vous 20 minutes avant le début avec votre confirmation.</p>",
                    "badge_image": self._image_b64("course_banner.svg"),
                },
                unique_domain=[("name", "=", name), ("company_id", "=", company.id)],
            )
            product = self._ensure_course_product(f"product_{key}", name, price, public_courses)
            ticket = self._upsert(
                "event.event.ticket",
                f"{key}_ticket",
                {
                    "event_id": event.id,
                    "name": "Billet standard",
                    "seats_max": seats,
                    "product_id": product.product_variant_id.id,
                    "price": price,
                },
                unique_domain=[("event_id", "=", event.id), ("name", "=", "Billet standard")],
            )
            events[key] = event
            tickets[key] = ticket

        order = self._ensure_sale_order(
            "sale_order_event_thieb",
            partners["portal_partners"]["adja_ndour"],
            users["users"]["khady_sarr"],
            [
                {
                    "product": tickets["event_thieb_signature"].product_id,
                    "qty": 2,
                    "price": tickets["event_thieb_signature"].price,
                    "event_id": events["event_thieb_signature"].id,
                    "event_ticket_id": tickets["event_thieb_signature"].id,
                }
            ],
            origin="Démo cours de cuisine",
        )

        second = self._ensure_sale_order(
            "sale_order_event_mocktail",
            partners["portal_partners"]["moussa_ndiour"],
            users["users"]["khady_sarr"],
            [
                {
                    "product": tickets["event_mocktails"].product_id,
                    "qty": 1,
                    "price": tickets["event_mocktails"].price,
                    "event_id": events["event_mocktails"].id,
                    "event_ticket_id": tickets["event_mocktails"].id,
                }
            ],
            origin="Démo cours mixologie",
        )

        return {
            "events": events,
            "tickets": tickets,
            "orders": [order, second],
        }

    def _ensure_website_demo(self, company, partners, catalog, course_data):
        website = self.env["website"].search([("company_id", "=", company.id)], limit=1)
        if website:
            website.write(
                {
                    "name": "Le Rendez Vous",
                    "company_id": company.id,
                }
            )
        for key in ["base_bissap_5l", "concentre_gingembre_5l", "bissap_premium_1l"]:
            catalog["products"][key].product_tmpl_id.write({"website_published": True})
        for event in course_data["events"].values():
            if "website_published" in event._fields:
                event.website_published = True

    def _ensure_knowledge_demo(self, company, users, partners, catalog, pos_data, sales_data, course_data):
        cover = self._ensure_knowledge_cover("knowledge_demo", "knowledge_cover.svg", "Couverture Démo Le Rendez Vous")
        root = self._upsert(
            "knowledge.article",
            "knowledge_demo_root",
            {
                "name": "Démo Le Rendez Vous",
                "icon": "🍽️",
                "internal_permission": "write",
                "cover_image_id": cover.id,
                "body": (
                    "<h1>Démo Le Rendez Vous</h1>"
                    "<p>Ce dossier contient toute la documentation embarquée pour exploiter la base de démonstration sans préparation manuelle.</p>"
                    "<p>Vous y trouverez les accès, l'organigramme, les salles, les POS, les écrans cuisine, les scénarios B2C/B2B, les cours de cuisine et un parcours multi-écrans guidé.</p>"
                    "<p><strong>Objectif :</strong> permettre une démonstration fluide, réaliste et répétable en restaurant, bar signature, site web et fabrication.</p>"
                ),
            },
            unique_domain=[("name", "=", "Démo Le Rendez Vous")],
        )

        department_labels = {
            "direction": "Direction",
            "salle": "Salle",
            "bar": "Bar signature",
            "cuisine": "Cuisine",
            "hygiene": "Hygiène",
            "b2b": "B2B et fabrication",
            "academie": "Académie culinaire",
        }
        usage_labels = {
            "direction": "Pilotage général, arbitrage, supervision",
            "salle": "Service en salle et suivi des tables",
            "bar": "Prise de commande et encaissement au bar",
            "cuisine": "Préparation et suivi des écrans cuisine",
            "hygiene": "Support opérationnel interne",
            "b2b": "Devis, fabrication, logistique et qualité",
            "academie": "Cours de cuisine et démonstrations événementielles",
        }
        pos_role_labels = {
            "advanced": "Profil avancé POS",
            "basic": "Profil caisse/service",
            "minimal": "Profil encaissement rapide",
        }

        internal_rows = "".join(
            (
                "<tr>"
                f"<td><strong>{member['name']}</strong></td>"
                f"<td>{member['job_title']}</td>"
                f"<td>{department_labels.get(member['department'], member['department'])}</td>"
                f"<td><code>{member['email']}</code></td>"
                f"<td><code>{self.INTERNAL_PASSWORD}</code></td>"
                f"<td><code>{member['phone']}</code></td>"
                f"<td>{member.get('pin', '-')}</td>"
                f"<td>{member.get('barcode', '-')}</td>"
                f"<td>{pos_role_labels.get(member.get('pos_role'), 'Pas de connexion POS dédiée')}</td>"
                f"<td>{usage_labels.get(member['department'], 'Usage interne')}</td>"
                "</tr>"
            )
            for member in TEAM_MEMBERS
        )
        portal_rows = "".join(
            (
                "<tr>"
                f"<td><strong>{customer['name']}</strong></td>"
                f"<td><code>{customer['email']}</code></td>"
                f"<td><code>{self.CLIENT_PASSWORD}</code></td>"
                f"<td>{customer['phone']}</td>"
                "<td>Client portail pour website et cours</td>"
                "</tr>"
            )
            for customer in PORTAL_CUSTOMERS
        )
        user_reference_blocks = "".join(
            (
                "<div class='mb-3 p-2 border rounded'>"
                f"<h4>{member['name']} <small class='text-muted'>- {member['job_title']}</small></h4>"
                f"<p><strong>Pôle :</strong> {department_labels.get(member['department'], member['department'])}<br/>"
                f"<strong>Login :</strong> <code>{member['email']}</code><br/>"
                f"<strong>Mot de passe :</strong> <code>{self.INTERNAL_PASSWORD}</code><br/>"
                f"<strong>Téléphone :</strong> <code>{member['phone']}</code><br/>"
                f"<strong>PIN POS :</strong> <code>{member.get('pin', '-')}</code><br/>"
                f"<strong>Badge :</strong> <code>{member.get('barcode', '-')}</code><br/>"
                f"<strong>Usage :</strong> {usage_labels.get(member['department'], 'Usage interne')}<br/>"
                f"<strong>Type d'accès POS :</strong> {pos_role_labels.get(member.get('pos_role'), 'Pas de connexion POS dédiée')}</p>"
                "</div>"
            )
            for member in TEAM_MEMBERS
        )
        pos_pin_rows = "".join(
            (
                "<tr>"
                f"<td><strong>{member['name']}</strong></td>"
                f"<td>{department_labels.get(member['department'], member['department'])}</td>"
                f"<td><code>{member.get('pin', '-')}</code></td>"
                f"<td><code>{member.get('barcode', '-')}</code></td>"
                f"<td>{pos_role_labels.get(member.get('pos_role'), 'Pas de connexion POS dédiée')}</td>"
                "</tr>"
            )
            for member in TEAM_MEMBERS
            if member.get("pin")
        )
        screen_rows = (
            "<tr><td>Écran 1</td><td>Backend admin</td><td>Khadim Ndiaye</td><td><code>khadim.ndiaye@demo.lerendezvous.sn</code> / <code>Teranga2026!</code></td><td>Ouvrir les POS, écrans cuisine, devis, Knowledge</td></tr>"
            "<tr><td>Écran 2</td><td>POS Restaurant Salle</td><td>Mame Diarra Fall ou un serveur</td><td>PIN <code>1105</code>, <code>1106</code>, <code>1107</code>, <code>1108</code>, <code>1109</code></td><td>Prendre commande, suivre le service, encaisser</td></tr>"
            "<tr><td>Écran 3</td><td>Préparation Cuisine chaude</td><td>Mamadou Cissé</td><td><code>mamadou.cisse@demo.lerendezvous.sn</code> / <code>Teranga2026!</code></td><td>Faire avancer les plats jusqu'à l'étape prête</td></tr>"
            "<tr><td>Écran 4</td><td>Préparation Boissons &amp; desserts</td><td>Oumar Faye</td><td><code>oumar.faye@demo.lerendezvous.sn</code> / <code>Teranga2026!</code></td><td>Préparer boissons, mocktails et desserts</td></tr>"
            "<tr><td>Écran 5</td><td>POS Bar Signature</td><td>Marième Sy ou Pape Moussa Ndiaye</td><td>PIN <code>1110</code>, <code>1111</code>, <code>1112</code></td><td>Tester les boissons et l'encaissement séparé</td></tr>"
            "<tr><td>Écran 6</td><td>Site web / portail</td><td>Sokhna Diallo, Moussa Ndiour ou Adja Ndour</td><td><code>Client2026!</code></td><td>Commander en ligne ou consulter les cours</td></tr>"
        )
        article_specs = [
            (
                "knowledge_demarrage",
                "Démarrage rapide",
                "🚀",
                (
                    "<h2>Démarrage rapide</h2>"
                    "<p>Cette base est conçue pour une démonstration complète restaurant + bar + web + B2B sans préparation manuelle. "
                    "Le plus simple est de laisser l'article <strong>Knowledge</strong> ouvert sur un écran admin pendant toute la démonstration.</p>"
                    "<ol>"
                    "<li>Connectez-vous au backend avec <code>khadim.ndiaye@demo.lerendezvous.sn</code> / <code>Teranga2026!</code>.</li>"
                    "<li>Ouvrez <strong>Knowledge &gt; Démo Le Rendez Vous</strong> et gardez l'article <strong>Démarrage rapide</strong> ouvert comme conducteur.</li>"
                    "<li>Depuis <strong>Point de Vente</strong>, ouvrez <strong>Restaurant Salle</strong> dans une première fenêtre POS.</li>"
                    "<li>Ouvrez ensuite <strong>Bar Signature</strong> dans une seconde fenêtre POS.</li>"
                    "<li>Depuis les fiches des écrans de préparation, ouvrez <strong>Cuisine chaude</strong> puis <strong>Boissons &amp; desserts</strong>.</li>"
                    "<li>Dans une autre fenêtre navigateur, ouvrez le site web pour le B2C et les cours de cuisine.</li>"
                    "<li>Si vous faites la démo B2B, gardez une fenêtre backend sur les devis, OF et factures.</li>"
                    "</ol>"
                    "<h3>Ordre de démonstration recommandé</h3>"
                    "<ol>"
                    "<li>Salle et cuisine</li>"
                    "<li>Service et paiement</li>"
                    "<li>Bar signature</li>"
                    "<li>Website B2C</li>"
                    "<li>Cours de cuisine</li>"
                    "<li>B2B et fabrication</li>"
                    "</ol>"
                    "<p><strong>Important :</strong> le chargement de démo est silencieux. Aucun email métier n'est envoyé pendant l'installation.</p>"
                ),
            ),
            (
                "knowledge_organigramme",
                "Organigramme complet",
                "🏢",
                (
                    "<h2>Organigramme</h2>"
                    "<p>Une seule société : <strong>Le Rendez Vous</strong>, basée à Dakar.</p>"
                    "<ul>"
                    "<li>Direction : Khadim Ndiaye, Awa Diop, Fatou Bâ</li>"
                    "<li>Salle : Mame Diarra Fall, Ibrahima Sarr, Amy Ndao, Cheikh Seck, Coumba Gueye</li>"
                    "<li>Bar signature : Marième Sy, Pape Moussa Ndiaye, Sokhna Kane</li>"
                    "<li>Cuisine : Mamadou Cissé, Ndèye Khady Lo, Abdou Aziz Ba, Oumar Faye</li>"
                    "<li>Hygiène : Astou Mbaye, Binta Sène</li>"
                    "<li>B2B / fabrication : Serigne Dia, Lamine Gomis, Rokhaya Diallo</li>"
                    "<li>Académie culinaire : Khady Sarr</li>"
                    "</ul>"
                ),
            ),
            (
                "knowledge_utilisateurs",
                "Utilisateurs, mots de passe et PIN",
                "👥",
                (
                    "<h2>Comment lire cette fiche</h2>"
                    "<p>Chaque ligne ci-dessous précise <strong>qui est la personne</strong>, <strong>son rôle</strong>, "
                    "<strong>son identifiant</strong>, <strong>son mot de passe</strong>, et si elle utilise le POS, "
                    "<strong>son PIN</strong> et son badge. Cette fiche sert de référence unique pendant toute la démonstration.</p>"
                    "<h2>Utilisateurs internes</h2>"
                    "<table class='table table-sm table-bordered'>"
                    "<thead><tr><th>Nom</th><th>Rôle</th><th>Pôle</th><th>Login</th><th>Mot de passe</th><th>Téléphone</th><th>PIN POS</th><th>Badge</th><th>Profil POS</th><th>Usage</th></tr></thead>"
                    f"<tbody>{internal_rows}</tbody></table>"
                    "<h3>Mémo rapide des accès POS</h3>"
                    "<table class='table table-sm table-bordered'>"
                    "<thead><tr><th>Nom</th><th>Pôle</th><th>PIN</th><th>Badge</th><th>Niveau POS</th></tr></thead>"
                    f"<tbody>{pos_pin_rows}</tbody></table>"
                    "<h3>Lecture métier rapide</h3>"
                    "<ul>"
                    "<li><strong>Khadim Ndiaye</strong> : administrateur de démonstration, ouvre les écrans, pilote la narration et vérifie les données.</li>"
                    "<li><strong>Mame Diarra Fall</strong> : cheffe de salle, meilleur profil pour démontrer le flux serveur et l'écran <em>Service</em>.</li>"
                    "<li><strong>Ibrahima Sarr</strong>, <strong>Amy Ndao</strong>, <strong>Cheikh Seck</strong> : serveurs terrain, idéals pour montrer une équipe qui travaille en parallèle.</li>"
                    "<li><strong>Coumba Gueye</strong> : hôtesse/caisse restaurant, utile pour la partie addition et encaissement.</li>"
                    "<li><strong>Marième Sy</strong>, <strong>Pape Moussa Ndiaye</strong>, <strong>Sokhna Kane</strong> : équipe bar signature.</li>"
                    "<li><strong>Mamadou Cissé</strong> et <strong>Oumar Faye</strong> : profils à utiliser sur les écrans de préparation.</li>"
                    "<li><strong>Serigne Dia</strong>, <strong>Lamine Gomis</strong>, <strong>Rokhaya Diallo</strong> : profils B2B, fabrication et qualité.</li>"
                    "<li><strong>Khady Sarr</strong> : formatrice pour les cours de cuisine.</li>"
                    "</ul>"
                    "<h2>Clients portail</h2>"
                    "<table class='table table-sm table-bordered'>"
                    "<thead><tr><th>Nom</th><th>Login</th><th>Mot de passe</th><th>Téléphone</th><th>Usage</th></tr></thead>"
                    f"<tbody>{portal_rows}</tbody></table>"
                    "<p><strong>Convention générale :</strong> tous les utilisateurs internes utilisent le mot de passe "
                    f"<code>{self.INTERNAL_PASSWORD}</code> et tous les clients portail utilisent <code>{self.CLIENT_PASSWORD}</code>.</p>"
                    "<h2>Fiches détaillées par utilisateur</h2>"
                    f"{user_reference_blocks}"
                ),
            ),
            (
                "knowledge_architecture_pos",
                "Architecture des POS et écrans cuisine",
                "🧭",
                (
                    "<h2>Architecture opérationnelle</h2>"
                    "<ul>"
                    "<li>POS Restaurant Salle : service en salle, cuisine, addition, paiement.</li>"
                    "<li>POS Bar Signature : boissons premium sans alcool et caisse dédiée.</li>"
                    "<li>Écran cuisine chaude : plats signatures et accompagnements.</li>"
                    "<li>Écran boissons & desserts : mocktails, boissons fraîches, desserts.</li>"
                    "<li>Salle intérieure : 4 tables de 4 à 8 couverts.</li>"
                    "<li>Salon privé : 2 tables premium de 8 couverts.</li>"
                    "<li>Salon boissons : 5 tables de 2 à 6 couverts.</li>"
                    "</ul>"
                    "<h3>Rôle de chaque écran</h3>"
                    "<ul>"
                    "<li><strong>Backend admin</strong> : narration, ouverture des actions, contrôle des commandes, devis, factures et Knowledge.</li>"
                    "<li><strong>Restaurant Salle</strong> : prise de commande à table, envoi cuisine, suivi du service, demande d'addition et paiement.</li>"
                    "<li><strong>Bar Signature</strong> : démonstration d'un second point de vente avec son équipe, ses tables et ses moyens d'encaissement.</li>"
                    "<li><strong>Cuisine chaude</strong> : progression des plats jusqu'à l'état prêt et déclenchement des notifications serveur.</li>"
                    "<li><strong>Boissons &amp; desserts</strong> : préparation parallèle des boissons et desserts, utile pour montrer la coordination multi-écrans.</li>"
                    "</ul>"
                    f"<p>Responsable notifications service : <strong>{users['users']['mame_diarra_fall'].name}</strong>.</p>"
                ),
            ),
            (
                "knowledge_multi_ecrans",
                "Protocole multi-écrans",
                "🖥️",
                (
                    "<h2>Configuration recommandée</h2>"
                    "<p>La démonstration fonctionne très bien avec 4 à 6 fenêtres ou appareils distincts.</p>"
                    "<table class='table table-sm table-bordered'>"
                    "<thead><tr><th>Poste</th><th>Écran</th><th>Utilisateur</th><th>Accès</th><th>But</th></tr></thead>"
                    f"<tbody>{screen_rows}</tbody></table>"
                    "<h3>Règle simple pour la mise en scène</h3>"
                    "<ol>"
                    "<li>Un écran admin garde Knowledge ouvert.</li>"
                    "<li>Un écran POS salle joue le rôle du serveur.</li>"
                    "<li>Un écran cuisine chaude joue le rôle du chef.</li>"
                    "<li>Un écran boissons &amp; desserts joue le rôle du bar/dessert.</li>"
                    "<li>Un écran bar ou site web sert à montrer un second flux simultané.</li>"
                    "</ol>"
                    "<h3>Démo réaliste à plusieurs personnes</h3>"
                    "<p>Si vous êtes plusieurs, répartissez les rôles ainsi : Khadim Ndiaye à l'admin, Mame Diarra Fall au POS salle, "
                    "Mamadou Cissé à la cuisine, Oumar Faye aux boissons &amp; desserts, Pape Moussa Ndiaye au bar et un client portail sur le site.</p>"
                    "<h3>Ordre d'ouverture conseillé</h3>"
                    "<ol>"
                    "<li>Backend admin et Knowledge</li>"
                    "<li>POS Restaurant Salle avec PIN <code>1105</code></li>"
                    "<li>Écran Cuisine chaude avec <code>mamadou.cisse@demo.lerendezvous.sn</code></li>"
                    "<li>Écran Boissons &amp; desserts avec <code>oumar.faye@demo.lerendezvous.sn</code></li>"
                    "<li>POS Bar Signature avec PIN <code>1110</code> ou <code>1111</code></li>"
                    "<li>Site web avec un client portail <code>Client2026!</code></li>"
                    "</ol>"
                    "<h3>Conseil pratique</h3>"
                    "<p>Utilisez un profil navigateur différent par poste ou plusieurs fenêtres privées pour éviter les conflits de session.</p>"
                ),
            ),
            (
                "knowledge_catalogue",
                "Catalogue produits et familles",
                "📦",
                (
                    "<h2>Catalogue</h2>"
                    "<ul>"
                    "<li>Restaurant : Thiéboudienne rouge, Yassa poulet, Mafé boeuf, Soupou kandja, Domoda, Poisson braisé citron, Poulet braisé, Pastels de poisson, Thiakry, Dégué, Crème bouye.</li>"
                    "<li>Bar signature : Bissap, Gingembre, Bouye, Ditakh, Jus de tamarin, Citronnade menthe, Citron gingembre tonic, Bouye vanille, Café Touba, Infusion menthe cannelle, Teranga Sunrise, Dakar Breeze.</li>"
                    "<li>B2B : bases 5L, concentrés, marinades, sauces et mixes d'épices.</li>"
                    "<li>Cours : ateliers premium vendus via événements.</li>"
                    "</ul>"
                    "<p>La base contient un volume enrichi de produits démonstration et <strong>31 nomenclatures</strong> pour montrer la cuisine, le bar et la fabrication.</p>"
                ),
            ),
            (
                "knowledge_fournisseurs",
                "Fournisseurs et plan de réapprovisionnement",
                "🚚",
                (
                    "<h2>Réseau fournisseurs</h2>"
                    "<ul>"
                    + "".join(f"<li>{supplier['name']}</li>" for supplier in SUPPLIERS)
                    + "</ul>"
                    f"<p>Ticket de rupture simulé : <strong>{self._ref('replenishment_poisson_rupture').name}</strong>.</p>"
                ),
            ),
            (
                "knowledge_flux_b2c",
                "Parcours B2C web et POS",
                "🛍️",
                (
                    "<h2>Parcours B2C</h2>"
                    "<h3>Flux restaurant en salle</h3>"
                    "<ol>"
                    "<li>Le serveur se connecte au POS avec son PIN et ouvre une table dans <strong>Restaurant Salle</strong>.</li>"
                    "<li>Il prend la commande du client, choisit les produits et valide l'envoi en préparation.</li>"
                    "<li>Le POS envoie automatiquement les lignes vers les écrans concernés : cuisine chaude d'un côté, boissons &amp; desserts de l'autre.</li>"
                    "<li>Le suivi serveur reste disponible dans le POS grâce au module <strong>pos_restaurant_kitchen_stock_control</strong>.</li>"
                    "<li>Quand la préparation arrive à l'état prêt, le serveur reçoit la notification et voit la commande dans l'écran <em>Service</em>.</li>"
                    "<li>Le serveur prend au pass, sert la table, demande l'addition puis encaisse.</li>"
                    "</ol>"
                    "<h3>Flux site web</h3>"
                    "<ol>"
                    "<li>Le client portail se connecte au site avec son login et le mot de passe <code>Client2026!</code>.</li>"
                    "<li>Il consulte les produits publiés, les catégories publiques et les cours de cuisine.</li>"
                    "<li>Il ajoute un produit emballé ou un atelier au panier.</li>"
                    "<li>La commande reste visible côté backend pour la narration commerciale et le suivi B2C.</li>"
                    "</ol>"
                    "<p>Le site et le POS peuvent être montrés en parallèle pour illustrer un commerce omnicanal.</p>"
                ),
            ),
            (
                "knowledge_flux_b2b",
                "Parcours B2B et fabrication",
                "🏭",
                (
                    "<h2>Parcours B2B</h2>"
                    f"<p><strong>Devis de démonstration :</strong> {sales_data['quotation'].name}</p>"
                    f"<p><strong>Commande confirmée :</strong> {sales_data['confirmed_order'].name}</p>"
                    f"<p><strong>Facture brouillon :</strong> {sales_data['invoice'].name or 'générée'}</p>"
                    "<ol>"
                    "<li>Le commercial B2B se connecte avec <code>serigne.dia@demo.lerendezvous.sn</code>.</li>"
                    "<li>Il ouvre un devis hôtel ou restaurant et présente les quantités, prix et délais.</li>"
                    "<li>Il confirme ensuite une commande B2B déjà préparée.</li>"
                    "<li>La fabrication s'appuie sur les nomenclatures et les opérations de production.</li>"
                    "<li>Le backend permet ensuite de montrer la livraison et la facture associée.</li>"
                    "</ol>"
                    "<p>Ce volet sert à montrer que la même entreprise gère à la fois le restaurant, le retail et la production B2B.</p>"
                ),
            ),
            (
                "knowledge_flux_cours",
                "Parcours cours de cuisine",
                "👩🏾‍🍳",
                (
                    "<h2>Académie culinaire</h2>"
                    "<ul>"
                    + "".join(f"<li>{event.name}</li>" for event in course_data["events"].values())
                    + "</ul>"
                    "<ol>"
                    "<li>La formatrice Khady Sarr présente les ateliers disponibles.</li>"
                    "<li>Le client peut découvrir les cours depuis le site ou depuis le backend.</li>"
                    "<li>Les événements, billets et commandes sont déjà prêts pour la démonstration.</li>"
                    "<li>Le chargement reste silencieux : pas d'emails ni de PDF inutiles pendant l'installation.</li>"
                    "</ol>"
                ),
            ),
            (
                "knowledge_demo_guidee",
                "Démo guidée de A à Z",
                "🎬",
                (
                    "<h2>Démo guidée complète</h2>"
                    "<p>Cette séquence est le scénario principal à suivre devant un prospect ou un client. Elle raconte l'histoire métier complète : "
                    "accueil en salle, prise de commande, préparation, service, addition, paiement, puis contrôle côté backend.</p>"
                    "<h3>Acteurs à mobiliser</h3>"
                    "<ul>"
                    "<li><strong>Narrateur / administrateur</strong> : Khadim Ndiaye, login <code>khadim.ndiaye@demo.lerendezvous.sn</code>, mot de passe <code>Teranga2026!</code>.</li>"
                    "<li><strong>Cheffe de salle</strong> : Mame Diarra Fall, PIN <code>1105</code>, supervise le service et peut reprendre la main pendant la démo.</li>"
                    "<li><strong>Serveur terrain</strong> : Ibrahima Sarr, PIN <code>1106</code>, profil idéal pour jouer la prise de commande à table.</li>"
                    "<li><strong>Serveuse terrain</strong> : Amy Ndao, PIN <code>1107</code>, utile pour montrer une seconde personne en salle.</li>"
                    "<li><strong>Cuisine chaude</strong> : Mamadou Cissé, login <code>mamadou.cisse@demo.lerendezvous.sn</code>, mot de passe <code>Teranga2026!</code>.</li>"
                    "<li><strong>Boissons &amp; desserts</strong> : Oumar Faye, login <code>oumar.faye@demo.lerendezvous.sn</code>, mot de passe <code>Teranga2026!</code>.</li>"
                    "<li><strong>Hôtesse / caisse</strong> : Coumba Gueye, PIN <code>1109</code>, parfaite pour la partie addition et encaissement.</li>"
                    "<li><strong>Bar</strong> : Pape Moussa Ndiaye, PIN <code>1111</code>, pour montrer un second flux commercial en parallèle.</li>"
                    "<li><strong>Client web / portail</strong> : Sokhna Diallo, mot de passe <code>Client2026!</code>.</li>"
                    "</ul>"
                    "<h3>Écrans à ouvrir avant de commencer</h3>"
                    "<ol>"
                    "<li><strong>Écran 1</strong> : backend admin avec Knowledge, Point de Vente et Commandes.</li>"
                    "<li><strong>Écran 2</strong> : POS <strong>Restaurant Salle</strong>, connecté avec le PIN du serveur.</li>"
                    "<li><strong>Écran 3</strong> : écran <strong>Cuisine chaude</strong>.</li>"
                    "<li><strong>Écran 4</strong> : écran <strong>Boissons &amp; desserts</strong>.</li>"
                    "<li><strong>Écran 5</strong> : POS <strong>Bar Signature</strong> en option.</li>"
                    "<li><strong>Écran 6</strong> : site web / portail client en option.</li>"
                    "</ol>"
                    "<h3>Scénario restaurant recommandé</h3>"
                    "<p>Commande conseillée pour la mise en scène : <strong>Pastels de poisson</strong>, <strong>Thiéboudienne rouge</strong>, "
                    "<strong>Thiakry</strong> et <strong>Bissap</strong>. Cette combinaison permet de montrer un flux réparti entre cuisine chaude et boissons &amp; desserts.</p>"
                    "<h3>Déroulé de A à Z</h3>"
                    "<ol>"
                    "<li><strong>Ouverture du dispositif</strong> : Khadim Ndiaye ouvre Knowledge sur l'article courant, puis affiche les écrans POS et cuisine. "
                    "Le narrateur rappelle les rôles et annonce qu'une table va être servie en temps réel.</li>"
                    "<li><strong>Accueil et placement</strong> : Coumba Gueye ou Mame Diarra Fall annonce l'arrivée du client. "
                    "Le serveur ouvre la <strong>Table 2</strong> de la <strong>Salle intérieure</strong> dans <em>Restaurant Salle</em>.</li>"
                    "<li><strong>Prise de commande</strong> : Ibrahima Sarr se connecte avec le PIN <code>1106</code>, ajoute les produits, "
                    "ajoute au besoin une note client ou une note interne, puis vérifie que la commande est bien associée à la table et au serveur.</li>"
                    "<li><strong>Validation et envoi cuisine</strong> : le serveur clique sur <em>Envoyer en cuisine</em>. "
                    "C'est le moment clé où la commande devient opérationnelle et où le flux de préparation démarre.</li>"
                    "<li><strong>Distribution automatique par poste</strong> : l'entrée et le plat apparaissent sur <strong>Cuisine chaude</strong>, "
                    "tandis que la boisson et le dessert apparaissent sur <strong>Boissons &amp; desserts</strong>.</li>"
                    "<li><strong>Travail cuisine</strong> : Mamadou Cissé fait avancer les lignes chaudes, Oumar Faye traite les boissons et desserts. "
                    "Le narrateur peut commenter le fait que plusieurs postes travaillent en parallèle sur la même table.</li>"
                    "<li><strong>Notification serveur</strong> : lorsque l'étape prête est atteinte, le serveur reçoit la notification, "
                    "voit l'évolution sur l'écran <em>Service</em> et peut expliquer qu'il n'a plus besoin d'appeler la cuisine pour savoir si c'est prêt.</li>"
                    "<li><strong>Prise au pass</strong> : le serveur clique sur <em>Prendre au pass</em>. "
                    "Cette étape matérialise le moment où la salle récupère physiquement la commande.</li>"
                    "<li><strong>Service à table</strong> : une fois la commande déposée au client, le serveur clique sur <em>Marquer servie</em>. "
                    "Le manager peut montrer que l'état salle a changé en temps réel.</li>"
                    "<li><strong>Demande d'addition</strong> : à la demande du client, le serveur clique sur <em>Demander l'addition</em>. "
                    "Cela montre que le workflow ne s'arrête pas à la cuisine et couvre aussi la relation de fin de repas.</li>"
                    "<li><strong>Encaissement</strong> : Coumba Gueye ou le serveur passe au paiement. "
                    "Le moyen conseillé pour la démonstration est <strong>Wave</strong>, mais vous pouvez aussi montrer espèces, carte ou Orange Money.</li>"
                    "<li><strong>Clôture et traçabilité</strong> : Khadim Ndiaye retourne au backend pour montrer la commande, les états de service, "
                    "les informations de stock cuisine, les activités serveur et l'historique complet.</li>"
                    "</ol>"
                    "<h3>Message commercial à faire passer</h3>"
                    "<p>Le prospect doit comprendre que l'outil couvre toute la chaîne : la salle, la cuisine, le pass, le service, l'addition et le paiement, "
                    "avec une coordination multi-écrans et un pilotage temps réel.</p>"
                    "<h3>Extensions à montrer juste après</h3>"
                    "<ol>"
                    "<li><strong>Bar Signature</strong> : ouvrir la Table 10 et démontrer une vente boisson en parallèle avec le PIN <code>1111</code>.</li>"
                    "<li><strong>Website B2C</strong> : faire naviguer le client portail sur les produits et les cours.</li>"
                    "<li><strong>B2B</strong> : montrer le devis, la commande confirmée, la fabrication et la facture.</li>"
                    "</ol>"
                    "<h3>Script opérateur recommandé</h3>"
                    "<p>Le narrateur commente pendant que chaque opérateur exécute sa partie : "
                    "serveur sur le POS salle, cuisine sur l'écran de préparation, hôtesse au paiement, bar sur le POS bar, et admin sur le backend pour la vue globale.</p>"
                ),
            ),
            (
                "knowledge_flux_vente_a_z",
                "Flux de vente de A à Z",
                "🧾",
                (
                    "<h2>Flux complet de vente restaurant</h2>"
                    "<p>Cette fiche décrit le flux de vente standard à montrer dans la démo. "
                    "Elle peut être utilisée comme mode opératoire ou comme support de narration commerciale.</p>"
                    "<h3>Acteurs impliqués dans le flux principal</h3>"
                    "<ul>"
                    "<li><strong>Client</strong> : passe commande, consomme, demande l'addition et paie.</li>"
                    "<li><strong>Serveur</strong> : prend la commande, l'envoie en cuisine, suit l'avancement, sert, demande l'addition.</li>"
                    "<li><strong>Cuisine chaude</strong> : prépare les plats principaux et fait avancer les états.</li>"
                    "<li><strong>Boissons &amp; desserts</strong> : prépare les boissons et desserts en parallèle.</li>"
                    "<li><strong>Hôtesse / caisse</strong> : finalise l'encaissement si besoin.</li>"
                    "<li><strong>Manager</strong> : supervise la traçabilité et le contrôle métier côté backend.</li>"
                    "</ul>"
                    "<h3>Identifiants utiles pour jouer ce flux</h3>"
                    "<ul>"
                    "<li><strong>Serveur</strong> : Ibrahima Sarr, PIN <code>1106</code>.</li>"
                    "<li><strong>Cheffe de salle</strong> : Mame Diarra Fall, PIN <code>1105</code>.</li>"
                    "<li><strong>Hôtesse / caisse</strong> : Coumba Gueye, PIN <code>1109</code>.</li>"
                    "<li><strong>Cuisine chaude</strong> : <code>mamadou.cisse@demo.lerendezvous.sn</code> / <code>Teranga2026!</code>.</li>"
                    "<li><strong>Boissons &amp; desserts</strong> : <code>oumar.faye@demo.lerendezvous.sn</code> / <code>Teranga2026!</code>.</li>"
                    "</ul>"
                    "<ol>"
                    "<li><strong>Ouverture de table</strong> : le serveur choisit une salle et une table, par exemple <strong>Table 2</strong> de la <strong>Salle intérieure</strong>.</li>"
                    "<li><strong>Identification opérateur</strong> : il se connecte avec son PIN POS. Cette étape est essentielle car elle permet d'attribuer la commande à la bonne personne.</li>"
                    "<li><strong>Prise de commande</strong> : il ajoute plats, desserts et boissons, puis confirme les éventuelles notes client ou notes internes.</li>"
                    "<li><strong>Envoi en cuisine</strong> : la commande part automatiquement vers les écrans de préparation concernés.</li>"
                    "<li><strong>Contrôle stock cuisine</strong> : le module vérifie les flux de stock cuisine et peut remonter une alerte ou un besoin de réapprovisionnement si nécessaire.</li>"
                    "<li><strong>Préparation parallèle</strong> : cuisine chaude et boissons &amp; desserts traitent leurs postes respectifs sur des écrans distincts.</li>"
                    "<li><strong>État prêt</strong> : quand les étapes configurées sont atteintes, le serveur reçoit une notification et voit la commande dans l'écran <em>Service</em>.</li>"
                    "<li><strong>Prise en charge</strong> : le serveur clique sur <em>Prendre au pass</em> pour indiquer que la salle récupère la commande.</li>"
                    "<li><strong>Service client</strong> : après avoir apporté la commande, le serveur clique sur <em>Marquer servie</em>.</li>"
                    "<li><strong>Addition demandée</strong> : le serveur ou l'hôtesse déclenche l'étape <em>Demander l'addition</em>.</li>"
                    "<li><strong>Paiement</strong> : le client règle avec le moyen choisi. Pour la démonstration, il est recommandé de montrer <strong>Wave</strong>, puis d'expliquer les autres possibilités.</li>"
                    "<li><strong>Traçabilité</strong> : le manager revient au backend pour prouver que la commande, les états de service, les notifications et l'historique ont bien été enregistrés.</li>"
                    "</ol>"
                    "<h3>Où montrer chaque étape</h3>"
                    "<ul>"
                    "<li>Étapes 1 à 3 : <strong>POS Restaurant Salle</strong>.</li>"
                    "<li>Étapes 4 à 6 : <strong>écrans de préparation</strong> + notifications serveur.</li>"
                    "<li>Étapes 7 à 10 : <strong>écran Service</strong> puis <strong>paiement POS</strong>.</li>"
                    "<li>Étape 11 : <strong>backend Odoo</strong>.</li>"
                    "</ul>"
                    "<h3>Commande recommandée pour illustrer le flux</h3>"
                    "<p><strong>Pastels de poisson</strong> + <strong>Thiéboudienne rouge</strong> + <strong>Thiakry</strong> + <strong>Bissap</strong>. "
                    "Cette commande montre à la fois le flux cuisine, le flux dessert/boisson et la coordination serveur.</p>"
                    "<h3>Moyens de paiement à montrer</h3>"
                    "<ul>"
                    "<li>Espèces</li>"
                    "<li>Carte</li>"
                    "<li>Wave</li>"
                    "<li>Orange Money</li>"
                    "</ul>"
                    "<h3>Message métier à retenir</h3>"
                    "<p>Le système ne sert pas seulement à prendre une commande. Il orchestre toute l'opération restaurant : "
                    "qui prend la commande, qui prépare, quand la salle est notifiée, quand la commande est servie et comment le paiement est finalisé.</p>"
                ),
            ),
            (
                "knowledge_scenarios",
                "Guide des simulations",
                "🎭",
                (
                    "<h2>Scénarios à simuler</h2>"
                    "<ul>"
                    "<li>Service midi complet en salle.</li>"
                    "<li>Rupture de poisson avec réapprovisionnement cuisine.</li>"
                    "<li>Commande VIP au salon.</li>"
                    "<li>Saisie au poste central avec serveur obligatoire.</li>"
                    "<li>Heure de pointe au bar signature.</li>"
                    "<li>Commande web d'un produit emballé.</li>"
                    "<li>Inscription à un cours de cuisine.</li>"
                    "<li>Commande B2B hôtel avec OF et livraison.</li>"
                    "<li>Paiement mobile money.</li>"
                    "</ul>"
                    "<p>Chaque scénario peut être joué seul ou dans le cadre de la démonstration guidée ci-dessus.</p>"
                ),
            ),
        ]

        pinned_articles = [root]
        for suffix, name, icon, body in article_specs:
            article = self._upsert(
                "knowledge.article",
                suffix,
                {
                    "name": name,
                    "icon": icon,
                    "internal_permission": "write",
                    "parent_id": root.id,
                    "body": body,
                },
                unique_domain=[("name", "=", name), ("parent_id", "=", root.id)],
            )
            if suffix in {"knowledge_demarrage", "knowledge_multi_ecrans", "knowledge_demo_guidee", "knowledge_flux_vente_a_z"}:
                pinned_articles.append(article)

        team_users = self.env["res.users"].browse([user.id for user in users["users"].values()])
        pinned_users = self.env["res.users"]
        for candidate in [self.env.ref("base.user_admin", raise_if_not_found=False), self.env.user]:
            if candidate:
                pinned_users |= candidate
        pinned_users |= team_users
        self._ensure_knowledge_favorites(pinned_articles, pinned_users)

    # -------------------------------------------------------------------------
    # Delivery extension
    # -------------------------------------------------------------------------

    def _ensure_delivery_demo(self, company, users, partners, pos_data, catalog):
        if not self._is_module_installed("pos_restaurant_delivery_dispatch"):
            return
        restaurant_pos = pos_data["restaurant_pos"]
        rider_user_1 = self._upsert(
            "res.users",
            "user_rider_moussa_ba",
            {
                "name": "Moussa Ba",
                "login": "moussa.ba@demo.lerendezvous.sn",
                "email": "moussa.ba@demo.lerendezvous.sn",
                "lang": "fr_FR",
                "tz": "Africa/Dakar",
                "company_id": company.id,
                "company_ids": [Command.set([company.id])],
                "notification_type": "inbox",
                "password": self.INTERNAL_PASSWORD,
                "avatar_1920": self._image_b64("team_member.svg"),
                "group_ids": [Command.set([self._group("base.group_user").id, self._group("point_of_sale.group_pos_user").id])],
            },
            unique_domain=[("login", "=", "moussa.ba@demo.lerendezvous.sn")],
            context=self.USER_CREATE_CONTEXT,
        )
        rider_user_2 = self._upsert(
            "res.users",
            "user_rider_fallou_seck",
            {
                "name": "Fallou Seck",
                "login": "fallou.seck@demo.lerendezvous.sn",
                "email": "fallou.seck@demo.lerendezvous.sn",
                "lang": "fr_FR",
                "tz": "Africa/Dakar",
                "company_id": company.id,
                "company_ids": [Command.set([company.id])],
                "notification_type": "inbox",
                "password": self.INTERNAL_PASSWORD,
                "avatar_1920": self._image_b64("team_member.svg"),
                "group_ids": [Command.set([self._group("base.group_user").id, self._group("point_of_sale.group_pos_user").id])],
            },
            unique_domain=[("login", "=", "fallou.seck@demo.lerendezvous.sn")],
            context=self.USER_CREATE_CONTEXT,
        )
        rider_employee_1 = self._upsert(
            "hr.employee",
            "employee_rider_moussa_ba",
            {
                "name": "Moussa Ba",
                "company_id": company.id,
                "user_id": rider_user_1.id,
                "job_title": "Livreur premium",
                "department_id": users["departments"]["salle"].id,
                "work_email": "moussa.ba@demo.lerendezvous.sn",
                "mobile_phone": "+221 77 610 11 01",
                "work_phone": "+221 77 610 11 01",
                "image_1920": self._image_b64("team_member.svg"),
            },
            unique_domain=[("user_id", "=", rider_user_1.id)],
        )
        rider_employee_2 = self._upsert(
            "hr.employee",
            "employee_rider_fallou_seck",
            {
                "name": "Fallou Seck",
                "company_id": company.id,
                "user_id": rider_user_2.id,
                "job_title": "Livreur premium",
                "department_id": users["departments"]["salle"].id,
                "work_email": "fallou.seck@demo.lerendezvous.sn",
                "mobile_phone": "+221 77 610 11 02",
                "work_phone": "+221 77 610 11 02",
                "image_1920": self._image_b64("team_member.svg"),
            },
            unique_domain=[("user_id", "=", rider_user_2.id)],
        )
        restaurant_pos.write(
            {
                "delivery_dispatch_enabled": True,
                "delivery_auto_assign_enabled": True,
                "delivery_tracking_enabled": True,
                "delivery_mobile_api_enabled": True,
                "delivery_dispatch_user_id": users["users"]["awa_diop"].id,
                "delivery_require_customer_geo": True,
            }
        )
        zone_ngor = self._upsert(
            "pos.delivery.zone",
            "delivery_zone_ngor",
            {"name": "Ngor - Almadies", "company_id": company.id, "priority": 1},
            unique_domain=[("name", "=", "Ngor - Almadies"), ("company_id", "=", company.id)],
        )
        zone_plateau = self._upsert(
            "pos.delivery.zone",
            "delivery_zone_plateau",
            {"name": "Plateau - Corniche", "company_id": company.id, "priority": 2},
            unique_domain=[("name", "=", "Plateau - Corniche"), ("company_id", "=", company.id)],
        )
        rider1 = self._upsert(
            "pos.delivery.rider",
            "delivery_rider_moussa",
            {
                "name": "Moussa Ba",
                "user_id": rider_user_1.id,
                "employee_id": rider_employee_1.id,
                "company_id": company.id,
                "availability_state": "available",
                "vehicle_name": "Scooter Teranga 01",
                "vehicle_plate": "DK-101-LD",
                "vehicle_color": "Noir et or",
                "max_active_runs": 2,
                "zone_ids": [Command.set([zone_ngor.id, zone_plateau.id])],
                "latitude": 14.7421,
                "longitude": -17.5135,
                "last_seen_at": fields.Datetime.now(),
            },
            unique_domain=[("name", "=", "Moussa Ba"), ("company_id", "=", company.id)],
        )
        rider2 = self._upsert(
            "pos.delivery.rider",
            "delivery_rider_fallou",
            {
                "name": "Fallou Seck",
                "user_id": rider_user_2.id,
                "employee_id": rider_employee_2.id,
                "company_id": company.id,
                "availability_state": "busy",
                "vehicle_name": "Scooter Teranga 02",
                "vehicle_plate": "DK-202-LD",
                "vehicle_color": "Vert profond",
                "max_active_runs": 2,
                "zone_ids": [Command.set([zone_ngor.id])],
                "latitude": 14.7302,
                "longitude": -17.4899,
                "last_seen_at": fields.Datetime.now(),
            },
            unique_domain=[("name", "=", "Fallou Seck"), ("company_id", "=", company.id)],
        )
        restaurant_pos.delivery_rider_ids = [Command.set([rider1.id, rider2.id])]

        session = self.env["pos.session"].search([("config_id", "=", restaurant_pos.id), ("state", "!=", "closed")], limit=1)
        if not session:
            session = self.env["pos.session"].sudo().create({"config_id": restaurant_pos.id, "user_id": users["users"]["mame_diarra_fall"].id})
            session.action_pos_session_open()

        payloads = [
            (
                "delivery_order_pending_1",
                partners["portal_partners"]["sokhna_diallo"],
                {"latitude": 14.7483, "longitude": -17.5062, "street": "Ngor Virage"},
                [{"product_id": catalog["products"]["thieboudienne_rouge"].id, "qty": 2}],
                "pending_dispatch",
                False,
            ),
            (
                "delivery_order_pending_2",
                partners["portal_partners"]["moussa_ndiour"],
                {"latitude": 14.7418, "longitude": -17.5040, "street": "Route des Almadies"},
                [{"product_id": catalog["products"]["gingembre"].id, "qty": 3}],
                "ready_for_pickup",
                rider1,
            ),
            (
                "delivery_order_done_1",
                partners["portal_partners"]["adja_ndour"],
                {"latitude": 14.6937, "longitude": -17.4441, "street": "Plateau, Dakar"},
                [{"product_id": catalog["products"]["bissap"].id, "qty": 4}],
                "delivered",
                rider2,
            ),
        ]
        for suffix, partner, coords, items, state, rider in payloads:
            order = self._ref(suffix)
            if not order:
                order = self.env["pos.order"].sudo().create_mobile_delivery_order(
                    restaurant_pos,
                    {
                        "customer": {
                            "name": partner.name,
                            "phone": partner.phone or partner.mobile,
                            "street": coords["street"],
                            "city": "Dakar",
                            "latitude": coords["latitude"],
                            "longitude": coords["longitude"],
                        },
                        "items": items,
                        "note": "Commande mobile de démonstration",
                    },
                )
                self._ensure_xmlid(order, suffix)
            run = order.delivery_run_id
            if rider:
                run.rider_id = rider.id
            if state == "pending_dispatch":
                run.write({"state": "pending_dispatch", "rider_id": False})
            elif state == "ready_for_pickup":
                run.action_mark_ready_for_pickup()
            elif state == "delivered":
                run.action_accept()
                run.action_pickup()
                run.action_depart()
                run.action_deliver()

    # -------------------------------------------------------------------------
    # Cleanup helpers
    # -------------------------------------------------------------------------

    def _reset_sale_order(self, sale_order):
        invoices = sale_order.invoice_ids
        for invoice in invoices:
            if invoice.state == "posted":
                invoice.button_draft()
            invoice.button_cancel()
            invoice.unlink()
        for production in self.env["mrp.production"].search([("origin", "=", sale_order.name)]):
            if production.state not in {"cancel", "done"}:
                production.action_cancel()
            production.unlink()
        for picking in sale_order.picking_ids:
            if picking.state not in {"cancel", "done"}:
                picking.action_cancel()
            picking.unlink()
        if sale_order.state not in {"cancel", "draft"}:
            sale_order.action_cancel()
        sale_order.unlink()
