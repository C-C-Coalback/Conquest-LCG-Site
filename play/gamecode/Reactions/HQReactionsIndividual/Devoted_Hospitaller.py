async def devoted_hospitaller(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if not reaction.chosen_first_card:
        if primary_player.get_number() == game_update_string[1]:
            primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
            reaction.misc_counter += 1
            if reaction.misc_counter > 1:
                reaction.chosen_first_card = True
