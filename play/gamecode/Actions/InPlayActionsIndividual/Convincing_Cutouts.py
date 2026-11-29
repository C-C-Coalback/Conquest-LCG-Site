async def convincing_cutouts(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
            if not primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Warlord":
                if not secondary_player.check_for_warlord(planet_pos):
                    primary_player.move_unit_at_planet_to_hq(planet_pos, unit_pos)
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Enemy has a warlord at that planet.")
