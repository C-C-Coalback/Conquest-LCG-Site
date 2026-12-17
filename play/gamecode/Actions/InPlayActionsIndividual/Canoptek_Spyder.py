async def canoptek_spyder(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if self.action_object.position_of_actioned_card[0] == planet_pos:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army" and \
                        primary_player.get_faction_given_pos(planet_pos, unit_pos) == "Necrons":
                    primary_player.remove_damage_from_pos(planet_pos, unit_pos, 2, healing=True)
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    self.mask_jain_zar_check_actions(primary_player, secondary_player)
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not a Necrons army unit.")
