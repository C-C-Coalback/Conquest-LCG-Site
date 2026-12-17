async def reclamation_pool(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if primary_player.get_number() == game_update_string[1]:
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    primary_player.add_resources(2)
                    if primary_player.search_card_in_hq(current_reaction, ready_relevant=True):
                        self.create_reaction(current_reaction, primary_player.name_player,
                                             (int(primary_player.number), planet_pos, -1))
                    self.delete_reaction()
