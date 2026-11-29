async def summary_execution(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if self.action_object.misc_target_planet == planet_pos:
            if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                self.additional_icons_planets_eob[planet_pos].append("green")
                primary_player.draw_card()
                primary_player.resolve_played_any_event()
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Warlord is not at that planet.")
