async def exterminatus(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.round_number != chosen_planet:
        primary_player.destroy_all_cards_at_planet(chosen_planet, enemy_event=False)
        secondary_player.destroy_all_cards_at_planet(chosen_planet, enemy_event=True)
        await self.complete_destruction_checks()
        primary_player.resolve_played_any_event()
        self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Exterminatus cannot target the first planet.")
