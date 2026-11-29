from ...Phases import DeployPhase

async def vamii_industrial_complex(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if chosen_planet != self.round_number:
            card = self.card_to_deploy
            await self.discount_begin_routine(chosen_planet, card, primary_player)
            if card.check_for_a_trait("Elite"):
                primary_player.master_warpsmith_count = 0
            self.card_to_deploy = card
            if self.available_discounts > self.discounts_applied:
                self.stored_mode = self.mode
                self.mode = "DISCOUNT"
                self.planet_aiming_reticle_position = chosen_planet
                self.planet_aiming_reticle_active = True
            else:
                await DeployPhase.deploy_card_routine(self, name, chosen_planet, discounts=self.discounts_applied)
