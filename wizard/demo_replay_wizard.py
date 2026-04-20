from odoo import _, fields, models


class LerDvDemoReplayWizard(models.TransientModel):
    _name = "lerdv.demo.replay.wizard"
    _description = "Rejouer la démonstration Le Rendez Vous"

    note = fields.Html(
        readonly=True,
        default=lambda self: _(
            "<p>Ce wizard recharge l'environnement de démonstration <strong>Le Rendez Vous</strong>.</p>"
            "<ul>"
            "<li>Les données maîtres sont mises à jour de manière idempotente.</li>"
            "<li>Les scénarios de simulation sont recréés.</li>"
            "<li>Les mots de passe de démonstration sont réappliqués.</li>"
            "</ul>"
        ),
    )

    def action_replay_demo(self):
        self.ensure_one()
        self.env["lerdv.demo.loader"].sudo().replay_demo()
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("Démonstration rechargée"),
                "message": _("Les données de démonstration Le Rendez Vous ont été rechargées avec succès."),
                "type": "success",
                "sticky": False,
            },
        }
