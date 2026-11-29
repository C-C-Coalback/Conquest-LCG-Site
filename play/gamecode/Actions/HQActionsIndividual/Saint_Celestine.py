async def saint_celestine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
            self.action_object.misc_counter = self.action_object.misc_counter - 1
            if self.action_object.misc_counter < 1:
                card = primary_player.get_card_in_hand(primary_player.aiming_reticle_coords_hand)
                if card is None:
                    return None
                del primary_player.cards[primary_player.aiming_reticle_coords_hand]
                target_planet = self.action_object.position_of_actioned_card[0]
                final_pos = primary_player.add_card_to_planet(card, target_planet)
                if final_pos != -1:
                    primary_player.get_card_given_pos(target_planet, final_pos).saint_celestine_active = True
                primary_player.aiming_reticle_coords_hand = None
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "No Faith on that unit to spend.")
