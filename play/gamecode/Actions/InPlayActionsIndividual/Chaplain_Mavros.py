async def chaplain_mavros(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if self.get_blue_icon(planet_pos):
            if primary_player.get_faction_given_pos(planet_pos, unit_pos) == "Space Marines":
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOP")
                primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, rickety_warbuggy=True,
                                                    by_enemy_unit=False)
                self.mask_jain_zar_check_actions(primary_player, secondary_player)
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Space Marines unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not at a blue planet.")
