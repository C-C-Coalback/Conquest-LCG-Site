async def power_from_pain(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                secondary_player.resolve_played_any_event()
                secondary_player.torture_event_played(self.action_object.action_chosen)
                await secondary_player.dark_eldar_event_played()
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
