async def sudden_reinforcements(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.get_ready_given_pos(planet_pos, unit_pos):
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Transport"):
                primary_player.exhaust_given_pos(planet_pos, unit_pos)
                primary_player.summon_token_at_planet("Guardsman", planet_pos)
                primary_player.summon_token_at_planet("Guardsman", planet_pos)
                primary_player.resolve_played_any_event()
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Transport unit.")
