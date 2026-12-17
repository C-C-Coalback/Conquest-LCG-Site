async def ravenous_horror(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    og_pla, og_pos = self.action_object.position_of_actioned_card
    if planet_pos == og_pla:
        if og_pos != unit_pos:
            if primary_player.get_number() == player_owning_card.get_number():
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                        if og_pos > unit_pos:
                            og_pos = og_pos - 1
                        primary_player.increase_attack_of_unit_at_pos(og_pla, og_pos, 1, expiration="EOG")
                        primary_player.increase_health_of_unit_at_pos(og_pla, og_pos, 1, expiration="EOG")
                        primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                        self.action_object.position_of_actioned_card = (og_pla, og_pos)
                        self.mask_jain_zar_check_actions(primary_player, secondary_player)
                        self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
