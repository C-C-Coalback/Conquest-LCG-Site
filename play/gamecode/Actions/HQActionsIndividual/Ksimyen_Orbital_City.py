async def ksimyen_orbital_city(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.headquarters[unit_pos].get_is_unit():
                if primary_player.headquarters[unit_pos].check_for_a_trait("Ethereal", primary_player.etekh_trait):
                    self.action_object.misc_target_unit = (-2, unit_pos)
                    self.action_object.chosen_first_card = True
                    primary_player.set_aiming_reticle_in_play(-2, unit_pos, "blue")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an Ethereal unit.")
