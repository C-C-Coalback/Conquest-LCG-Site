from ...Phases import DeployPhase

async def behind_enemy_lines(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        planet_chosen = int(game_update_string[1])
        card = self.card_to_deploy
        await self.discount_begin_routine(planet_chosen, card, primary_player)
        self.action_object.chosen_second_card = True
        self.action_object.misc_target_planet = planet_chosen
        if card.check_for_a_trait("Elite"):
            primary_player.master_warpsmith_count = 0
        if self.available_discounts > self.discounts_applied:
            self.stored_mode = self.mode
            self.mode = "DISCOUNT"
            self.planet_aiming_reticle_position = int(game_update_string[1])
            self.planet_aiming_reticle_active = True
        else:
            await DeployPhase.deploy_card_routine(self, name, game_update_string[1],
                                                  discounts=self.discounts_applied)
