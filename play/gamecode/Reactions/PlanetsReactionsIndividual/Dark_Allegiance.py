from ...Phases import DeployPhase

async def dark_allegiance(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if self.card_to_deploy is not None:
        if self.card_to_deploy.get_card_type() == "Army":
            self.misc_player_storage = "RESOLVING DARK ALLEGIANCE"
            await DeployPhase.deploy_card_routine(self, name, chosen_planet, discounts=1)
            self.misc_player_storage = ""
            self.delete_reaction()
