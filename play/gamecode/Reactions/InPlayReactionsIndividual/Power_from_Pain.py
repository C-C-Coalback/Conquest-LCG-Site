async def power_from_pain(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if int(primary_player.get_number()) == int(og_num):
            planet_pos = int(game_update_string[2])
            unit_pos = int(game_update_string[3])
            if primary_player.get_card_given_pos(planet_pos, unit_pos).get_card_type() == "Army":
                primary_player.sacrifice_card_in_play(planet_pos, unit_pos)
                self.delete_reaction()
                await secondary_player.dark_eldar_event_played()
                secondary_player.torture_event_played("Power from Pain")
