async def soul_furnace(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if planet_pos == self.action_object.position_of_actioned_card[0]:
        if game_update_string[1] == primary_player.get_number():
            og_pla, og_pos = self.action_object.position_of_actioned_card
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Cultist"):
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    if unit_pos < og_pos:
                        og_pos = og_pos - 1
                    primary_player.increase_attack_of_unit_at_pos(og_pla, og_pos, 2, expiration="EOP")
                    primary_player.increase_health_of_unit_at_pos(og_pla, og_pos, 2, expiration="EOP")
                    primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Cultist unit.")
