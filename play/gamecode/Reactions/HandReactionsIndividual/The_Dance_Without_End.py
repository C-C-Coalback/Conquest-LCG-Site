from ...Phases import DeployPhase

async def the_dance_without_end(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    chosen_planet = self.reactions_needing_resolving[0].get_planet_pos()
    if reaction.chosen_first_card:
        card = primary_player.get_card_in_hand(hand_pos)
        if card is None:
            return None
        if card.get_name() != self.misc_target_choice and card.get_card_type() == "Army" and \
                card.check_for_a_trait("Harlequin"):
            reaction.chosen_second_card = True
            secondary_player.aiming_reticle_coords_hand = hand_pos
            secondary_player.aiming_reticle_color = "blue"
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
                await DeployPhase.deploy_card_routine(self, name, chosen_planet,
                                                        discounts=self.discounts_applied)
