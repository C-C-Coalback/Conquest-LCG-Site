async def vanguarding_horror(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if abs(chosen_planet - self.action_object.misc_target_planet) == 1:
            planet_pos, unit_pos = self.action_object.misc_target_unit
            primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                        self.action_object.position_of_actioned_card[1])
            primary_player.cards_in_reserve[planet_pos][unit_pos].aiming_reticle_color = None
            primary_player.cards_in_reserve[chosen_planet].append(
                primary_player.cards_in_reserve[planet_pos][unit_pos]
            )
            del primary_player.cards_in_reserve[planet_pos][unit_pos]
            self.mask_jain_zar_check_actions(primary_player, secondary_player)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Adjacent planet movement only.")
