async def conjuring_warmaster(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if planet_pos != self.action_object.position_of_actioned_card[0]:
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                    if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
                        if primary_player.move_unit_to_planet(
                                planet_pos, unit_pos, self.action_object.position_of_actioned_card[0]):
                            last_element_index = primary_player.count_units_at_planet(self.action_object.position_of_actioned_card[0]) - 1
                            primary_player.exhaust_given_pos(self.action_object.position_of_actioned_card[0],
                                                             last_element_index)
                            primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                        self.action_object.position_of_actioned_card[1])
                            self.mask_jain_zar_check_actions(primary_player, secondary_player)
                            self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an Elite unit.")
