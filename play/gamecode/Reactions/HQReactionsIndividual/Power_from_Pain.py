async def power_from_pain(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if primary_player.headquarters[unit_pos].get_card_type() == "Army":
        primary_player.sacrifice_card_in_hq(unit_pos)
        self.delete_reaction()
        await secondary_player.dark_eldar_event_played()
        secondary_player.torture_event_played("Power from Pain")
