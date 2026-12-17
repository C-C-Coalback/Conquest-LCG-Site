async def ancient_keeper_of_secrets(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.get_card_given_pos(planet_pos, unit_pos).check_for_a_trait(
                "Cultist", primary_player.etekh_trait):
            if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                if planet_pos == self.action_object.position_of_actioned_card[0]:
                    if self.action_object.position_of_actioned_card[1] > unit_pos:
                        self.action_object.position_of_actioned_card = (planet_pos, self.action_object.position_of_actioned_card[1] - 1)
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                primary_player.ready_given_pos(self.action_object.position_of_actioned_card[0],
                                               self.action_object.position_of_actioned_card[1])
                self.mask_jain_zar_check_actions(primary_player, secondary_player)
                self.action_cleanup()
                self.action_object.position_of_actioned_card = (-1, -1)
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Cultist unit.")
