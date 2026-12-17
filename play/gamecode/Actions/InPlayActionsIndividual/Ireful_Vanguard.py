async def ireful_vanguard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.position_of_actioned_card[0] == planet_pos:
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            self.queue_special_damage_begins_sound()
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 3, rickety_warbuggy=True)
            self.mask_jain_zar_check_actions(primary_player, secondary_player)
            primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                        self.action_object.position_of_actioned_card[1])
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
