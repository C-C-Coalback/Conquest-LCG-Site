async def canoness_vardina_bloodied(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
        if player_owning_card.check_for_trait_given_pos(planet_pos, unit_pos, "Ecclesiarchy"):
            if planet_pos == self.action_object.position_of_actioned_card[0]:
                player_owning_card.increase_faith_given_pos(planet_pos, unit_pos, 1)
                self.action_object.misc_counter = self.action_object.misc_counter - 1
                if self.action_object.misc_counter < 1:
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    self.mask_jain_zar_check_actions(primary_player, secondary_player)
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not at the same planet.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an Ecclesiarchy unit.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
