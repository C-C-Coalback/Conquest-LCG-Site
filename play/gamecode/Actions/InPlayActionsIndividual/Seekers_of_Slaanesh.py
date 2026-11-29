async def seekers_of_slaanesh(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.misc_target_planet == planet_pos:
        if game_update_string[1] == primary_player.number:
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Cultist"):
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    pla, pos = self.action_object.position_of_actioned_card
                    if pos > unit_pos:
                        pos = pos - 1
                    primary_player.reset_aiming_reticle_in_play(pla, pos)
                    primary_player.draw_card()
                    self.action_object.position_of_actioned_card = (pla, pos)
                    self.mask_jain_zar_check_actions(primary_player, secondary_player)
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Cultist unit.")
