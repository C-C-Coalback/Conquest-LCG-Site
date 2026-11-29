async def the_dawnsinger(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    primary_player.deck.insert(0, primary_player.cards[hand_pos])
    del primary_player.cards[hand_pos]
    reaction.misc_counter += 1
    if reaction.misc_counter > 1:
        self.delete_reaction()
